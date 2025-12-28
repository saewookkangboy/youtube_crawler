# 🔗 Instagram 크롤러 통합 가이드

## 📋 개요

이 가이드는 YouTube 크롤러에 Instagram 크롤러를 통합하는 방법을 설명합니다.

## 🎯 통합 단계

### 1단계: 의존성 설치

```bash
# 방법 1: 자동 설치 스크립트 사용
./setup_instagram.sh

# 방법 2: 수동 설치
pip install playwright beautifulsoup4 requests
playwright install chromium
```

### 2단계: 기본 테스트

```bash
# Instagram 크롤러 테스트
python3 test_instagram.py
```

예상 출력:
```
🧪 Instagram 크롤러 테스트
============================================================
1️⃣ 해시태그 검색 테스트
------------------------------------------------------------
검색 해시태그: #python
✅ 5개의 게시물을 찾았습니다!
...
```

### 3단계: 통합 UI 실행

```bash
# 통합 Streamlit UI 실행
streamlit run app_unified.py
```

## 🏗️ 아키텍처

### 파일 구조

```
youtube_crawler-1/
├── youtube_crawler.py      # YouTube 크롤러 (기존)
├── instagram_crawler.py    # Instagram 크롤러 (신규)
├── app.py                  # YouTube 전용 UI (기존)
├── app_unified.py          # 통합 UI (신규)
├── test_instagram.py       # Instagram 테스트 (신규)
└── requirements_instagram.txt  # 추가 의존성
```

### 코드 재사용

Instagram 크롤러는 YouTube 크롤러의 다음 컴포넌트를 재사용합니다:

- ✅ `ConfigManager` - 설정 관리
- ✅ `CacheManager` - 캐시 시스템
- ✅ `PerformanceMonitor` - 성능 모니터링
- ✅ `RetryManager` - 재시도 로직

## 🔄 사용 방법

### Python 코드에서 사용

```python
import asyncio
from instagram_crawler import InstagramCrawler
from youtube_crawler import ConfigManager

async def main():
    config = ConfigManager()
    config.update({
        'headless': True,
        'cache_enabled': True
    })
    
    async with InstagramCrawler(config=config) as crawler:
        # 해시태그 검색
        posts = await crawler.search_hashtag("python", max_posts=20)
        print(f"검색된 게시물: {len(posts)}개")
        
        # 프로필 조회
        profile = await crawler.get_profile_info("instagram")
        print(f"팔로워: {profile.get('followers')}")

asyncio.run(main())
```

### Streamlit UI에서 사용

```bash
streamlit run app_unified.py
```

UI에서:
1. 플랫폼 선택 (YouTube / Instagram)
2. Instagram 선택 시:
   - 해시태그 검색 탭
   - 프로필 조회 탭
   - 데이터 분석 탭

## 🔧 설정

### 환경 변수

`.env` 파일에 추가:

```env
# Instagram 크롤러 설정
INSTAGRAM_HEADLESS=true
INSTAGRAM_CACHE_ENABLED=true
INSTAGRAM_RETRY_COUNT=3
INSTAGRAM_WAIT_TIME=2.0
```

### 코드에서 설정

```python
from youtube_crawler import ConfigManager

config = ConfigManager()
config.update({
    'headless': True,        # 헤드리스 모드
    'cache_enabled': True,   # 캐시 활성화
    'retry_count': 3,        # 재시도 횟수
    'wait_time': 2.0,        # 대기 시간(초)
    'timeout': 30            # 타임아웃(초)
})
```

## 📊 데이터 형식

### 해시태그 검색 결과

```json
{
    "hashtag": "python",
    "url": "https://www.instagram.com/p/ABC123/",
    "post_id": "ABC123",
    "crawled_at": "2025-01-15T10:30:00"
}
```

### 프로필 정보

```json
{
    "username": "instagram",
    "bio": "프로필 소개",
    "followers": "100만",
    "following": "100",
    "posts_count": "1,000",
    "profile_pic": "https://...",
    "url": "https://www.instagram.com/instagram/",
    "crawled_at": "2025-01-15T10:30:00"
}
```

## 🐛 문제 해결

### Playwright 설치 오류

```bash
# macOS
brew install playwright

# Linux
sudo apt-get install playwright

# 수동 설치
python3 -m playwright install chromium
python3 -m playwright install-deps chromium
```

### 임포트 오류

```python
# instagram_crawler.py가 같은 디렉토리에 있는지 확인
import sys
sys.path.append('/path/to/youtube_crawler-1')
from instagram_crawler import InstagramCrawler
```

### 브라우저 실행 오류

```bash
# 의존성 재설치
playwright install chromium --force
playwright install-deps chromium
```

## 🚀 다음 단계

### 완료된 작업
- ✅ Instagram 크롤러 구현
- ✅ 통합 UI 생성
- ✅ 테스트 스크립트 작성
- ✅ 설치 스크립트 작성

### 향후 개선 사항
- [ ] dev-agent-kit과의 통합
- [ ] Graph API 지원 추가
- [ ] 배치 처리 기능
- [ ] 데이터베이스 저장 기능

## 📚 관련 문서

- [INSTAGRAM_TECHNOLOGY_ALTERNATIVES.md](./INSTAGRAM_TECHNOLOGY_ALTERNATIVES.md) - 기술 대안 분석
- [INSTAGRAM_QUICK_START.md](./INSTAGRAM_QUICK_START.md) - 빠른 시작 가이드
- [INSTAGRAM_SETUP.md](./INSTAGRAM_SETUP.md) - 상세 설정 가이드

## 💡 팁

1. **캐시 활용**: 동일한 데이터 재요청 시 캐시 사용으로 속도 향상
2. **Rate Limiting**: 요청 간격을 충분히 두어 차단 방지
3. **에러 처리**: 네트워크 오류 시 자동 재시도
4. **성능 모니터링**: `get_performance_metrics()`로 성능 추적

---

**작성일**: 2025년 1월  
**버전**: 1.0.0

