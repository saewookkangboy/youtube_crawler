# 📸 Instagram 데이터 수집 기술 대안 분석

**작성 일자**: 2025년 1월  
**상태**: ✅ 최신 정보 반영

---

## 🚨 현재 상황

### Instagram API 현황
- ❌ **Instagram Basic Display API**: 2024년 12월 4일 공식 중단
- ✅ **Instagram Graph API**: 비즈니스/크리에이터 계정만 사용 가능
- ⚠️ **웹 크롤링**: 이용약관 위반 가능성, 계정 차단 위험

---

## 🎯 추천 기술 스택 (우선순위별)

### 1. 🥇 **Playwright + 현재 YouTube 크롤러 구조 재사용** (가장 빠른 구현)

**장점:**
- ✅ 현재 YouTube 크롤러 구조 재사용 가능
- ✅ Selenium보다 빠르고 안정적
- ✅ 헤드리스 브라우저 자동화
- ✅ JavaScript 렌더링 완벽 지원
- ✅ 멀티 브라우저 지원 (Chromium, Firefox, WebKit)

**구현 시간**: 2-3일  
**안정성**: ⭐⭐⭐⭐  
**속도**: ⭐⭐⭐⭐⭐

**구조:**
```python
instagram_crawler/
├── instagram_crawler.py      # YouTubeCrawler와 유사한 구조
├── services/
│   ├── instagram_service.py  # 비즈니스 로직
│   └── graph_api_client.py   # Graph API 클라이언트 (선택)
├── utils/
│   ├── playwright_manager.py # Playwright 관리
│   └── rate_limiter.py       # Rate limiting
└── app_instagram.py          # Streamlit UI (기존 app.py 확장)
```

**핵심 코드 예시:**
```python
from playwright.async_api import async_playwright
from youtube_crawler import ConfigManager, CacheManager

class InstagramCrawler:
    def __init__(self, config: Optional[ConfigManager] = None):
        self.config = config or ConfigManager()
        self.cache = CacheManager(cache_dir="instagram_cache")
        self.browser = None
        self.context = None
        
    async def setup_browser(self):
        """Playwright 브라우저 설정"""
        playwright = await async_playwright().start()
        self.browser = await playwright.chromium.launch(
            headless=self.config.get('headless'),
            args=['--no-sandbox', '--disable-dev-shm-usage']
        )
        self.context = await self.browser.new_context(
            user_agent='Mozilla/5.0...',
            viewport={'width': 1920, 'height': 1080}
        )
    
    async def search_hashtags(self, hashtag: str, max_posts: int = 20):
        """해시태그 검색"""
        page = await self.context.new_page()
        await page.goto(f"https://www.instagram.com/explore/tags/{hashtag}/")
        # 데이터 추출 로직
        await self.browser.close()
```

---

### 2. 🥈 **Instagram Graph API + Playwright 하이브리드** (가장 안정적)

**장점:**
- ✅ 공식 API 사용 (안정성 최고)
- ✅ Playwright로 API 제한 보완
- ✅ 비즈니스 계정 필요 (제한적)

**구현 시간**: 3-5일  
**안정성**: ⭐⭐⭐⭐⭐  
**속도**: ⭐⭐⭐⭐

**구조:**
```python
instagram_crawler/
├── api/
│   ├── graph_api_client.py   # Graph API 클라이언트
│   └── oauth_handler.py       # OAuth 2.0 인증
├── crawler/
│   └── playwright_crawler.py  # Playwright 크롤러
└── services/
    └── hybrid_service.py      # API + 크롤링 통합
```

**Graph API 사용 예시:**
```python
import requests

class InstagramGraphAPIClient:
    def __init__(self, access_token: str):
        self.access_token = access_token
        self.base_url = "https://graph.instagram.com"
    
    def get_user_profile(self, user_id: str):
        """사용자 프로필 조회"""
        url = f"{self.base_url}/{user_id}"
        params = {
            'fields': 'id,username,account_type,media_count',
            'access_token': self.access_token
        }
        response = requests.get(url, params=params)
        return response.json()
    
    def search_hashtag(self, hashtag: str):
        """해시태그 검색 (비즈니스 계정 필요)"""
        url = f"{self.base_url}/ig_hashtag_search"
        params = {
            'user_id': self.user_id,
            'q': hashtag,
            'access_token': self.access_token
        }
        response = requests.get(url, params=params)
        return response.json()
```

---

### 3. 🥉 **MCP (Model Context Protocol) 기반 접근** (최신 기술)

**장점:**
- ✅ 플랫폼 독립적
- ✅ 확장성 우수
- ✅ 여러 소셜 미디어 통합 가능

**구현 시간**: 5-7일  
**안정성**: ⭐⭐⭐⭐  
**속도**: ⭐⭐⭐

**MCP 서버 구조:**
```python
# mcp_instagram_server.py
from mcp.server import Server
from mcp.types import Tool, TextContent

app = Server("instagram-mcp")

@app.list_tools()
async def list_tools() -> list[Tool]:
    return [
        Tool(
            name="search_instagram_hashtag",
            description="인스타그램 해시태그 검색",
            inputSchema={
                "type": "object",
                "properties": {
                    "hashtag": {"type": "string"},
                    "max_posts": {"type": "integer"}
                }
            }
        ),
        Tool(
            name="get_instagram_profile",
            description="인스타그램 프로필 정보 조회",
            inputSchema={
                "type": "object",
                "properties": {
                    "username": {"type": "string"}
                }
            }
        )
    ]

@app.call_tool()
async def call_tool(name: str, arguments: dict):
    if name == "search_instagram_hashtag":
        # Playwright 또는 Graph API 호출
        return TextContent(
            type="text",
            text=json.dumps(results)
        )
```

---

### 4. 🔧 **Skills/Agent 기반 접근** (AI 에이전트)

**장점:**
- ✅ 자동화된 데이터 수집
- ✅ 지능형 에러 처리
- ✅ 학습 가능

**구현 시간**: 7-10일  
**안정성**: ⭐⭐⭐  
**속도**: ⭐⭐⭐

**구조:**
```python
# instagram_agent.py
from langchain.agents import AgentExecutor, create_react_agent
from langchain.tools import Tool

instagram_tools = [
    Tool(
        name="InstagramHashtagSearch",
        func=search_hashtag,
        description="인스타그램 해시태그로 게시물 검색"
    ),
    Tool(
        name="InstagramProfileLookup",
        func=get_profile,
        description="인스타그램 사용자 프로필 조회"
    )
]

agent = create_react_agent(
    llm=llm,
    tools=instagram_tools,
    prompt=prompt
)
```

---

## 🚀 빠른 구현 가이드 (추천: Playwright)

### Step 1: 의존성 설치

```bash
pip install playwright beautifulsoup4 requests
playwright install chromium
```

### Step 2: 기본 크롤러 구조

```python
# instagram_crawler.py
from playwright.async_api import async_playwright
import asyncio
from typing import List, Dict, Optional
from datetime import datetime

class InstagramCrawler:
    """Instagram 크롤러 - Playwright 기반"""
    
    def __init__(self, headless: bool = True):
        self.headless = headless
        self.browser = None
        self.context = None
        
    async def __aenter__(self):
        await self.setup()
        return self
        
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.close()
        
    async def setup(self):
        """브라우저 초기화"""
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch(
            headless=self.headless,
            args=['--no-sandbox']
        )
        self.context = await self.browser.new_context(
            user_agent='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
            viewport={'width': 1920, 'height': 1080}
        )
        
    async def search_hashtag(self, hashtag: str, max_posts: int = 20) -> List[Dict]:
        """해시태그 검색"""
        page = await self.context.new_page()
        
        try:
            url = f"https://www.instagram.com/explore/tags/{hashtag}/"
            await page.goto(url, wait_until='networkidle')
            
            # 스크롤하여 게시물 로드
            posts = []
            for _ in range(3):  # 3번 스크롤
                await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                await page.wait_for_timeout(2000)
                
            # 게시물 데이터 추출
            post_elements = await page.query_selector_all('article a')
            for element in post_elements[:max_posts]:
                href = await element.get_attribute('href')
                if href and '/p/' in href:
                    posts.append({
                        'url': f"https://www.instagram.com{href}",
                        'hashtag': hashtag,
                        'crawled_at': datetime.now().isoformat()
                    })
                    
            return posts
            
        finally:
            await page.close()
            
    async def get_profile_info(self, username: str) -> Dict:
        """프로필 정보 조회"""
        page = await self.context.new_page()
        
        try:
            url = f"https://www.instagram.com/{username}/"
            await page.goto(url, wait_until='networkidle')
            
            # 프로필 정보 추출
            profile_data = {
                'username': username,
                'followers': await self._extract_followers(page),
                'following': await self._extract_following(page),
                'posts_count': await self._extract_posts_count(page),
                'bio': await self._extract_bio(page),
                'profile_pic': await self._extract_profile_pic(page)
            }
            
            return profile_data
            
        finally:
            await page.close()
            
    async def _extract_followers(self, page):
        """팔로워 수 추출"""
        # 실제 구현 필요
        pass
        
    async def close(self):
        """리소스 정리"""
        if self.browser:
            await self.browser.close()
        if self.playwright:
            await self.playwright.stop()

# 사용 예시
async def main():
    async with InstagramCrawler(headless=True) as crawler:
        # 해시태그 검색
        posts = await crawler.search_hashtag("python", max_posts=10)
        print(f"Found {len(posts)} posts")
        
        # 프로필 조회
        profile = await crawler.get_profile_info("instagram")
        print(profile)

if __name__ == "__main__":
    asyncio.run(main())
```

### Step 3: YouTube 크롤러와 통합

```python
# app_unified.py (Streamlit)
import streamlit as st
from instagram_crawler import InstagramCrawler
from youtube_crawler import YouTubeCrawler

st.title("소셜 미디어 크롤러")

platform = st.selectbox("플랫폼 선택", ["YouTube", "Instagram"])

if platform == "Instagram":
    hashtag = st.text_input("해시태그 입력")
    if st.button("검색"):
        async def search():
            async with InstagramCrawler() as crawler:
                posts = await crawler.search_hashtag(hashtag)
                st.write(posts)
        asyncio.run(search())
```

---

## 📊 기술 비교표

| 기술 | 구현 시간 | 안정성 | 속도 | 확장성 | 추천도 |
|------|----------|--------|------|--------|--------|
| **Playwright** | 2-3일 | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | 🥇 |
| **Graph API + Playwright** | 3-5일 | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | 🥈 |
| **MCP** | 5-7일 | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | 🥉 |
| **Skills/Agent** | 7-10일 | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⚠️ |

---

## 🎯 최종 추천

### 빠른 구현이 필요한 경우
→ **Playwright 기반 크롤러** (현재 YouTube 크롤러 구조 재사용)

### 장기적 안정성이 필요한 경우
→ **Graph API + Playwright 하이브리드** (비즈니스 계정 필요)

### 여러 플랫폼 통합이 필요한 경우
→ **MCP 기반 접근** (확장성 우수)

---

## ⚠️ 주의사항

1. **이용약관 준수**: Instagram의 이용약관을 반드시 확인하고 준수
2. **Rate Limiting**: 요청 간격 조절 (초당 1-2회 권장)
3. **User-Agent 로테이션**: 차단 방지를 위한 User-Agent 다양화
4. **프록시 사용**: 대량 수집 시 프록시 사용 고려
5. **법적 책임**: 크롤링 데이터 사용 시 법적 책임 확인

---

## 📚 참고 자료

- [Playwright 공식 문서](https://playwright.dev/python/)
- [Instagram Graph API 문서](https://developers.facebook.com/docs/instagram-api)
- [MCP 공식 문서](https://modelcontextprotocol.io/)
- [YouTube 크롤러 구조 참고](./youtube_crawler.py)

---

**작성자**: AI Assistant  
**최종 업데이트**: 2025년 1월

