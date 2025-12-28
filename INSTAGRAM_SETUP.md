# 📸 Instagram 크롤러 설정 가이드

## 🚀 빠른 시작

### 1단계: 의존성 설치

```bash
# Playwright 설치
pip install playwright beautifulsoup4 requests

# 또는 requirements 파일 사용
pip install -r requirements_instagram.txt

# Playwright 브라우저 설치 (필수!)
playwright install chromium
```

### 2단계: 기본 테스트

```bash
# Instagram 크롤러 테스트
python test_instagram.py
```

### 3단계: Streamlit UI 실행

```bash
# 통합 UI 실행
streamlit run app_unified.py
```

## 📋 기능

### ✅ 구현된 기능

1. **해시태그 검색**
   - 해시태그로 게시물 검색
   - 최대 게시물 수 설정
   - 캐시 지원

2. **프로필 조회**
   - 사용자 프로필 정보 조회
   - 팔로워/팔로잉/게시물 수
   - 프로필 사진 및 바이오

3. **데이터 분석**
   - 수집된 데이터 시각화
   - CSV/JSON 다운로드

### 🔄 YouTube 크롤러와의 통합

- 동일한 설정 관리 (`ConfigManager`)
- 동일한 캐시 시스템 (`CacheManager`)
- 동일한 성능 모니터링 (`PerformanceMonitor`)
- 통합 Streamlit UI

## ⚙️ 설정

### 환경 변수 (선택사항)

```bash
# .env 파일에 추가
INSTAGRAM_HEADLESS=true
INSTAGRAM_CACHE_ENABLED=true
INSTAGRAM_RETRY_COUNT=3
INSTAGRAM_WAIT_TIME=2.0
```

### 코드에서 설정

```python
from youtube_crawler import ConfigManager
from instagram_crawler import InstagramCrawler

config = ConfigManager()
config.update({
    'headless': True,        # 헤드리스 모드
    'cache_enabled': True,   # 캐시 활성화
    'retry_count': 3,        # 재시도 횟수
    'wait_time': 2.0         # 대기 시간(초)
})

async with InstagramCrawler(config=config) as crawler:
    posts = await crawler.search_hashtag("python")
```

## 🐛 문제 해결

### Playwright 설치 오류

```bash
# macOS
brew install playwright

# Linux
sudo apt-get install playwright

# 수동 설치
python -m playwright install chromium
```

### 브라우저 실행 오류

```bash
# 의존성 확인
playwright install-deps chromium
```

### 타임아웃 오류

```python
# 설정에서 타임아웃 증가
config.update({
    'timeout': 60  # 기본값: 30초
})
```

### 메모리 부족

```python
# 헤드리스 모드 사용
config.update({
    'headless': True
})
```

## 📊 사용 예시

### 해시태그 검색

```python
import asyncio
from instagram_crawler import InstagramCrawler

async def main():
    async with InstagramCrawler() as crawler:
        posts = await crawler.search_hashtag("python", max_posts=20)
        print(f"검색된 게시물: {len(posts)}개")

asyncio.run(main())
```

### 프로필 조회

```python
async def main():
    async with InstagramCrawler() as crawler:
        profile = await crawler.get_profile_info("instagram")
        print(f"팔로워: {profile.get('followers')}")

asyncio.run(main())
```

## ⚠️ 주의사항

1. **Rate Limiting**: 요청 간격을 충분히 두세요 (2-3초 권장)
2. **이용약관**: Instagram 이용약관을 준수하세요
3. **캐시 활용**: 동일한 데이터 재요청 시 캐시 사용
4. **에러 처리**: 네트워크 오류 시 자동 재시도

## 🔗 관련 파일

- `instagram_crawler.py` - Instagram 크롤러 구현
- `app_unified.py` - 통합 Streamlit UI
- `test_instagram.py` - 테스트 스크립트
- `INSTAGRAM_TECHNOLOGY_ALTERNATIVES.md` - 기술 대안 분석
- `INSTAGRAM_QUICK_START.md` - 빠른 시작 가이드

## 📚 다음 단계

1. ✅ 의존성 설치 완료
2. ✅ 기본 테스트 완료
3. 🔄 Streamlit UI 통합
4. 🔄 dev-agent-kit과의 통합 (선택사항)

