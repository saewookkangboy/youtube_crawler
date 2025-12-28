"""
Instagram 크롤러 - Playwright 기반 (대폭 개선 버전)
현재 YouTube 크롤러 구조를 재사용하여 빠르게 구현
"""
import asyncio
import time
import json
import re
from typing import List, Dict, Optional, Any
from datetime import datetime
from playwright.async_api import async_playwright, Browser, BrowserContext, Page, TimeoutError as PlaywrightTimeoutError
import logging

# YouTube 크롤러의 유틸리티 재사용
from youtube_crawler import ConfigManager, CacheManager, PerformanceMonitor, RetryManager

logger = logging.getLogger(__name__)


class InstagramCrawler:
    """
    Instagram 크롤러 클래스 (대폭 개선 버전)
    
    Playwright를 사용하여 Instagram 데이터를 수집합니다.
    최신 Instagram 구조에 맞춰 개선되었습니다.
    
    Example:
        >>> async with InstagramCrawler() as crawler:
        ...     posts = await crawler.search_hashtag("python", max_posts=10)
        ...     profile = await crawler.get_profile_info("instagram")
    """
    
    def __init__(self, config: Optional[ConfigManager] = None):
        """
        InstagramCrawler 초기화
        
        Args:
            config: 설정 관리자 (None이면 기본 설정 사용)
        """
        self.config = config or ConfigManager()
        self.cache = CacheManager(cache_dir="instagram_cache") if self.config.get('cache_enabled') else None
        self.monitor = PerformanceMonitor()
        self.retry_manager = RetryManager(
            max_retries=self.config.get('retry_count', 5),
            base_delay=self.config.get('wait_time', 2.0)
        )
        
        self.playwright = None
        self.browser: Optional[Browser] = None
        self.context: Optional[BrowserContext] = None
        self.username = self.config.get('instagram_username')
        self.password = self.config.get('instagram_password')
        
    async def __aenter__(self):
        """비동기 컨텍스트 매니저 진입"""
        await self.setup()
        return self
        
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """비동기 컨텍스트 매니저 종료"""
        await self.close()
        
    async def setup(self):
        """브라우저 초기화"""
        try:
            self.monitor.start_timer('browser_setup')
            logger.info("Playwright 브라우저 초기화 중...")
            
            self.playwright = await async_playwright().start()
            
            # 브라우저 옵션 설정 (개선)
            browser_args = [
                '--no-sandbox',
                '--disable-dev-shm-usage',
                '--disable-blink-features=AutomationControlled',
                '--disable-web-security',
                '--disable-features=IsolateOrigins,site-per-process',
                '--disable-site-isolation-trials',
                '--lang=ko-KR'
            ]
            
            self.browser = await self.playwright.chromium.launch(
                headless=self.config.get('headless', True),
                args=browser_args
            )
            
            # 브라우저 컨텍스트 생성 (개선)
            self.context = await self.browser.new_context(
                user_agent='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                viewport={'width': 1920, 'height': 1080},
                locale='ko-KR',
                timezone_id='Asia/Seoul',
                permissions=['geolocation'],
                geolocation={'latitude': 37.5665, 'longitude': 126.9780},  # 서울
                color_scheme='light'
            )
            
            # 자동화 감지 방지 (강화)
            await self.context.add_init_script("""
                // webdriver 속성 제거
                Object.defineProperty(navigator, 'webdriver', {
                    get: () => undefined
                });
                
                // Chrome 객체 추가
                window.chrome = {
                    runtime: {}
                };
                
                // Permissions API 모킹
                const originalQuery = window.navigator.permissions.query;
                window.navigator.permissions.query = (parameters) => (
                    parameters.name === 'notifications' ?
                        Promise.resolve({ state: Notification.permission }) :
                        originalQuery(parameters)
                );
                
                // Plugins 모킹
                Object.defineProperty(navigator, 'plugins', {
                    get: () => [1, 2, 3, 4, 5]
                });
                
                // Languages 모킹
                Object.defineProperty(navigator, 'languages', {
                    get: () => ['ko-KR', 'ko', 'en-US', 'en']
                });
            """)
            
            self.monitor.end_timer('browser_setup')
            logger.info("브라우저 초기화 완료")
            
        except Exception as e:
            logger.error(f"브라우저 초기화 실패: {e}")
            raise
    
    async def _wait_for_element(self, page: Page, selector: str, timeout: int = 10000, multiple: bool = False):
        """요소가 나타날 때까지 대기"""
        try:
            if multiple:
                await page.wait_for_selector(selector, timeout=timeout, state='attached')
            else:
                await page.wait_for_selector(selector, timeout=timeout, state='visible')
            return True
        except PlaywrightTimeoutError:
            return False
    
    async def _check_login_required(self, page: Page) -> bool:
        """로그인이 필요한지 확인"""
        try:
            # 로그인 페이지 또는 로그인 요구 메시지 확인
            login_indicators = [
                'input[name="username"]',
                'input[aria-label*="전화번호"]',
                'input[aria-label*="사용자 이름"]',
                'button:has-text("로그인")',
                'a[href*="/accounts/login"]'
            ]
            
            for indicator in login_indicators:
                if await page.query_selector(indicator):
                    return True
            return False
        except:
            return False
    
    async def _login_if_needed(self, page: Page) -> bool:
        """필요시 로그인 수행"""
        if not self.username or not self.password:
            return False
        
        try:
            if await self._check_login_required(page):
                logger.info("로그인이 필요합니다. 로그인 시도 중...")
                
                # 로그인 페이지로 이동
                await page.goto("https://www.instagram.com/accounts/login/", wait_until='networkidle', timeout=30000)
                await page.wait_for_timeout(2000)
                
                # 사용자명 입력
                username_input = await page.wait_for_selector('input[name="username"]', timeout=10000)
                await username_input.fill(self.username)
                await page.wait_for_timeout(500)
                
                # 비밀번호 입력
                password_input = await page.wait_for_selector('input[name="password"]', timeout=10000)
                await password_input.fill(self.password)
                await page.wait_for_timeout(500)
                
                # 로그인 버튼 클릭
                login_button = await page.wait_for_selector('button[type="submit"]', timeout=10000)
                await login_button.click()
                
                # 로그인 완료 대기
                await page.wait_for_timeout(5000)
                
                # 로그인 성공 확인
                if not await self._check_login_required(page):
                    logger.info("로그인 성공")
                    return True
                else:
                    logger.warning("로그인 실패")
                    return False
        except Exception as e:
            logger.error(f"로그인 중 오류: {e}")
            return False
        
        return False
    
    async def search_hashtag(
        self, 
        hashtag: str, 
        max_posts: int = 20,
        scroll_count: int = 5
    ) -> List[Dict[str, Any]]:
        """
        해시태그로 게시물 검색 (대폭 개선)
        
        Args:
            hashtag: 검색할 해시태그 (예: "python")
            max_posts: 최대 수집할 게시물 수
            scroll_count: 스크롤 횟수
        
        Returns:
            게시물 정보 리스트
        """
        self.monitor.start_timer(f'hashtag_search_{hashtag}')
        
        # 캐시 확인
        cache_key = f"hashtag_{hashtag}_{max_posts}"
        if self.cache:
            cached_result = self.cache.get(cache_key)
            if cached_result:
                logger.info(f"캐시된 해시태그 검색 결과 사용: {hashtag}")
                return cached_result
        
        page = await self.context.new_page()
        posts = []
        
        try:
            # 해시태그 페이지로 이동
            normalized_hashtag = hashtag.replace('#', '').strip()
            url = f"https://www.instagram.com/explore/tags/{normalized_hashtag}/"
            logger.info(f"해시태그 페이지 접속: {url}")
            
            await page.goto(url, wait_until='networkidle', timeout=60000)
            await page.wait_for_timeout(3000)  # 초기 로딩 대기
            
            # 로그인 필요 확인 및 처리
            await self._login_if_needed(page)
            
            # 페이지가 완전히 로드될 때까지 대기
            await page.wait_for_timeout(2000)
            
            # 여러 선택자로 게시물 그리드 확인
            grid_selectors = [
                'article',
                'div[role="main"] article',
                'main article',
                'section article'
            ]
            
            grid_found = False
            for selector in grid_selectors:
                if await self._wait_for_element(page, selector, timeout=5000):
                    grid_found = True
                    logger.debug(f"게시물 그리드 발견: {selector}")
                    break
            
            if not grid_found:
                logger.warning("게시물 그리드를 찾을 수 없습니다. 스크롤 시도...")
            
            # 스크롤하여 게시물 로드 (개선)
            for i in range(scroll_count):
                # 스크롤
                await page.evaluate("""
                    () => {
                        window.scrollTo(0, document.body.scrollHeight);
                    }
                """)
                await page.wait_for_timeout(3000)  # 스크롤 후 대기 시간 증가
                
                # 추가 스크롤 (점진적)
                await page.evaluate("""
                    () => {
                        const scrollHeight = document.body.scrollHeight;
                        window.scrollBy(0, scrollHeight * 0.3);
                    }
                """)
                await page.wait_for_timeout(2000)
                
                logger.debug(f"스크롤 {i+1}/{scroll_count} 완료")
            
            # 게시물 링크 추출 (개선된 선택자)
            post_links = await page.evaluate("""
                () => {
                    const links = new Set();
                    
                    // 여러 선택자 시도
                    const selectors = [
                        'article a[href*="/p/"]',
                        'a[href*="/p/"]',
                        'div[role="main"] a[href*="/p/"]',
                        'main a[href*="/p/"]',
                        'section a[href*="/p/"]'
                    ];
                    
                    selectors.forEach(selector => {
                        document.querySelectorAll(selector).forEach(a => {
                            const href = a.getAttribute('href');
                            if (href && href.includes('/p/') && !href.includes('/reel/')) {
                                links.add(href);
                            }
                        });
                    });
                    
                    return Array.from(links).slice(0, 100);
                }
            """)
            
            logger.info(f"발견된 게시물 링크: {len(post_links)}개")
            
            # 게시물 정보 수집
            for link in post_links[:max_posts]:
                try:
                    post_url = f"https://www.instagram.com{link}" if not link.startswith('http') else link
                    post_id_match = re.search(r'/p/([^/]+)', link)
                    post_id = post_id_match.group(1) if post_id_match else link.split('/p/')[-1].rstrip('/')
                    
                    post_info = {
                        'hashtag': normalized_hashtag,
                        'url': post_url,
                        'post_id': post_id,
                        'crawled_at': datetime.now().isoformat()
                    }
                    posts.append(post_info)
                except Exception as e:
                    logger.debug(f"게시물 정보 추출 오류: {e}")
                    continue
            
            logger.info(f"해시태그 '{normalized_hashtag}' 검색 완료: {len(posts)}개 게시물")
            
            # 캐시 저장
            if self.cache and posts:
                self.cache.set(cache_key, posts)
            
            self.monitor.end_timer(f'hashtag_search_{normalized_hashtag}')
            return posts
            
        except Exception as e:
            logger.error(f"해시태그 검색 오류 ({hashtag}): {e}")
            import traceback
            logger.debug(traceback.format_exc())
            self.monitor.log_error('hashtag_search', e)
            return posts
            
        finally:
            await page.close()
    
    async def get_profile_info(self, username: str) -> Dict[str, Any]:
        """
        사용자 프로필 정보 조회 (대폭 개선)
        
        Args:
            username: Instagram 사용자명
        
        Returns:
            프로필 정보 딕셔너리
        """
        self.monitor.start_timer(f'profile_{username}')
        
        # 캐시 확인
        cache_key = f"profile_{username}"
        if self.cache:
            cached_result = self.cache.get(cache_key)
            if cached_result:
                logger.info(f"캐시된 프로필 정보 사용: {username}")
                return cached_result
        
        page = await self.context.new_page()
        
        try:
            normalized_username = username.replace('@', '').strip()
            url = f"https://www.instagram.com/{normalized_username}/"
            logger.info(f"프로필 페이지 접속: {url}")
            
            await page.goto(url, wait_until='networkidle', timeout=60000)
            await page.wait_for_timeout(3000)  # 초기 로딩 대기
            
            # 로그인 필요 확인 및 처리
            await self._login_if_needed(page)
            
            # 페이지가 완전히 로드될 때까지 대기
            await page.wait_for_timeout(2000)
            
            # 프로필 정보 추출 (개선된 선택자 및 로직)
            profile_data = await page.evaluate("""
                () => {
                    const data = {
                        username: window.location.pathname.replace(/^\\//, '').replace(/\\/$/, ''),
                        bio: '',
                        followers: '',
                        following: '',
                        posts_count: '',
                        profile_pic: '',
                        full_name: '',
                        is_verified: false,
                        is_private: false
                    };
                    
                    // 프로필 헤더 찾기
                    const headerSelectors = [
                        'header',
                        'section[role="region"]',
                        'div[role="main"] header',
                        'main header'
                    ];
                    
                    let header = null;
                    for (const selector of headerSelectors) {
                        header = document.querySelector(selector);
                        if (header) break;
                    }
                    
                    if (!header) {
                        return data;
                    }
                    
                    // 프로필 사진 추출
                    const imgSelectors = [
                        'header img',
                        'img[alt*="프로필 사진"]',
                        'img[alt*="profile picture"]',
                        'header section img'
                    ];
                    
                    for (const selector of imgSelectors) {
                        const img = header.querySelector(selector);
                        if (img && img.src) {
                            data.profile_pic = img.src;
                            break;
                        }
                    }
                    
                    // 전체 이름 추출
                    const nameSelectors = [
                        'header h2',
                        'header h1',
                        'header span',
                        'section h2'
                    ];
                    
                    for (const selector of nameSelectors) {
                        const nameEl = header.querySelector(selector);
                        if (nameEl && nameEl.textContent && nameEl.textContent.trim()) {
                            const text = nameEl.textContent.trim();
                            if (text && text.length > 0 && text !== data.username) {
                                data.full_name = text;
                                break;
                            }
                        }
                    }
                    
                    // 바이오 추출
                    const bioSelectors = [
                        'header section div span',
                        'header div span',
                        'section span'
                    ];
                    
                    for (const selector of bioSelectors) {
                        const spans = header.querySelectorAll(selector);
                        spans.forEach(span => {
                            const text = span.textContent || '';
                            if (text.length > 20 && text.length < 500 && !text.match(/^\\d+/) && !data.bio) {
                                data.bio = text.trim();
                            }
                        });
                    }
                    
                    // 통계 정보 추출 (개선)
                    const statSelectors = [
                        'header section ul li',
                        'header ul li',
                        'section ul li'
                    ];
                    
                    for (const selector of statSelectors) {
                        const stats = header.querySelectorAll(selector);
                        stats.forEach(li => {
                            const text = (li.textContent || '').trim();
                            const span = li.querySelector('span');
                            const spanText = span ? (span.textContent || '').trim() : '';
                            
                            // 게시물 수
                            if (text.includes('게시물') || text.includes('posts') || text.includes('post')) {
                                const match = text.match(/([\\d,]+)/);
                                if (match) {
                                    data.posts_count = match[1].replace(/,/g, '');
                                } else if (spanText) {
                                    data.posts_count = spanText.replace(/[^\\d]/g, '');
                                }
                            }
                            
                            // 팔로워 수
                            if (text.includes('팔로워') || text.includes('followers') || text.includes('follower')) {
                                const match = text.match(/([\\d,]+)/);
                                if (match) {
                                    data.followers = match[1].replace(/,/g, '');
                                } else if (spanText) {
                                    data.followers = spanText.replace(/[^\\d]/g, '');
                                }
                            }
                            
                            // 팔로잉 수
                            if (text.includes('팔로잉') || text.includes('following')) {
                                const match = text.match(/([\\d,]+)/);
                                if (match) {
                                    data.following = match[1].replace(/,/g, '');
                                } else if (spanText) {
                                    data.following = spanText.replace(/[^\\d]/g, '');
                                }
                            }
                        });
                        
                        if (data.posts_count && data.followers && data.following) {
                            break;
                        }
                    }
                    
                    // 인증 배지 확인
                    const verifiedBadge = header.querySelector('svg[aria-label*="인증됨"], svg[aria-label*="Verified"]');
                    if (verifiedBadge) {
                        data.is_verified = true;
                    }
                    
                    // 비공개 계정 확인
                    const privateIndicator = header.querySelector('span:has-text("비공개"), span:has-text("Private")');
                    if (privateIndicator) {
                        data.is_private = true;
                    }
                    
                    return data;
                }
            """)
            
            profile_data['username'] = normalized_username
            profile_data['url'] = url
            profile_data['crawled_at'] = datetime.now().isoformat()
            
            # 데이터 검증
            if not profile_data.get('followers') and not profile_data.get('posts_count'):
                logger.warning(f"프로필 데이터 추출이 불완전합니다: {username}")
            
            logger.info(f"프로필 정보 수집 완료: {normalized_username}")
            logger.debug(f"프로필 데이터: {json.dumps(profile_data, ensure_ascii=False, indent=2)}")
            
            # 캐시 저장
            if self.cache and profile_data:
                self.cache.set(cache_key, profile_data)
            
            self.monitor.end_timer(f'profile_{normalized_username}')
            return profile_data
            
        except Exception as e:
            logger.error(f"프로필 정보 조회 오류 ({username}): {e}")
            import traceback
            logger.debug(traceback.format_exc())
            self.monitor.log_error('profile_lookup', e)
            return {
                'username': username,
                'error': str(e),
                'crawled_at': datetime.now().isoformat()
            }
            
        finally:
            await page.close()
    
    async def get_post_details(self, post_url: str) -> Dict[str, Any]:
        """
        게시물 상세 정보 조회 (개선)
        
        Args:
            post_url: 게시물 URL
        
        Returns:
            게시물 상세 정보
        """
        self.monitor.start_timer('post_details')
        
        page = await self.context.new_page()
        
        try:
            logger.info(f"게시물 페이지 접속: {post_url}")
            await page.goto(post_url, wait_until='networkidle', timeout=60000)
            await page.wait_for_timeout(3000)
            
            # 로그인 필요 확인
            await self._login_if_needed(page)
            
            # 게시물 정보 추출 (개선)
            post_data = await page.evaluate("""
                () => {
                    const data = {
                        url: window.location.href,
                        caption: '',
                        likes: '',
                        comments: '',
                        timestamp: '',
                        author: '',
                        author_username: ''
                    };
                    
                    // 작성자 정보
                    const authorSelectors = [
                        'header a',
                        'article header a',
                        'section header a'
                    ];
                    
                    for (const selector of authorSelectors) {
                        const authorEl = document.querySelector(selector);
                        if (authorEl) {
                            data.author_username = authorEl.textContent?.trim() || '';
                            const href = authorEl.getAttribute('href');
                            if (href) {
                                data.author_username = href.replace(/^\\//, '').replace(/\\/$/, '');
                            }
                            break;
                        }
                    }
                    
                    // 캡션 추출
                    const captionSelectors = [
                        'article h1',
                        'article span',
                        'section span'
                    ];
                    
                    for (const selector of captionSelectors) {
                        const captionEl = document.querySelector(selector);
                        if (captionEl) {
                            const text = captionEl.textContent?.trim() || '';
                            if (text.length > 10) {
                                data.caption = text;
                                break;
                            }
                        }
                    }
                    
                    // 좋아요 수 추출
                    const likeSelectors = [
                        'section button span',
                        'article button span',
                        'span:has-text("좋아요")',
                        'span:has-text("likes")'
                    ];
                    
                    for (const selector of likeSelectors) {
                        const likeEl = document.querySelector(selector);
                        if (likeEl) {
                            const text = likeEl.textContent?.trim() || '';
                            const match = text.match(/([\\d,]+)/);
                            if (match) {
                                data.likes = match[1].replace(/,/g, '');
                                break;
                            }
                        }
                    }
                    
                    return data;
                }
            """)
            
            post_data['crawled_at'] = datetime.now().isoformat()
            
            self.monitor.end_timer('post_details')
            return post_data
            
        except Exception as e:
            logger.error(f"게시물 상세 정보 조회 오류: {e}")
            return {
                'url': post_url,
                'error': str(e),
                'crawled_at': datetime.now().isoformat()
            }
            
        finally:
            await page.close()
    
    def get_performance_metrics(self) -> Dict[str, Any]:
        """성능 메트릭 반환"""
        return self.monitor.get_metrics()
    
    async def close(self):
        """리소스 정리"""
        try:
            if self.context:
                await self.context.close()
            if self.browser:
                await self.browser.close()
            if self.playwright:
                await self.playwright.stop()
            logger.info("Instagram 크롤러 리소스 정리 완료")
        except Exception as e:
            logger.error(f"리소스 정리 중 오류: {e}")


# 사용 예시
async def main():
    """사용 예시"""
    config = ConfigManager()
    config.update({
        'headless': False,  # 디버깅을 위해 False로 설정
        'cache_enabled': True,
        'retry_count': 5,
        'wait_time': 2.0,
        # 선택적: 로그인 정보 (필요시)
        # 'instagram_username': 'your_username',
        # 'instagram_password': 'your_password'
    })
    
    async with InstagramCrawler(config=config) as crawler:
        # 해시태그 검색
        posts = await crawler.search_hashtag("python", max_posts=10)
        print(f"검색된 게시물: {len(posts)}개")
        for post in posts[:3]:
            print(f"  - {post['url']}")
        
        # 프로필 조회
        profile = await crawler.get_profile_info("instagram")
        print(f"\n프로필 정보:")
        print(f"  - 사용자명: {profile.get('username')}")
        print(f"  - 팔로워: {profile.get('followers')}")
        print(f"  - 게시물: {profile.get('posts_count')}")
        
        # 성능 메트릭
        metrics = crawler.get_performance_metrics()
        print(f"\n성능 메트릭: {metrics}")


if __name__ == "__main__":
    asyncio.run(main())
