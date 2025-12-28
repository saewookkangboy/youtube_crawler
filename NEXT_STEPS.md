# 🚀 다음 단계 실행 가이드

## ✅ 완료된 작업

1. ✅ Instagram 크롤러 구현 (`instagram_crawler.py`)
2. ✅ 통합 Streamlit UI 생성 (`app_unified.py`)
3. ✅ 테스트 스크립트 작성 (`test_instagram.py`)
4. ✅ 설치 스크립트 작성 (`setup_instagram.sh`)
5. ✅ 문서화 완료

## 📋 실행 순서

### Step 1: 의존성 설치

```bash
# 자동 설치 (권장)
./setup_instagram.sh

# 또는 수동 설치
pip install playwright beautifulsoup4 requests
playwright install chromium
```

### Step 2: 기본 테스트

```bash
# Instagram 크롤러 테스트
python3 test_instagram.py
```

**예상 결과:**
- 해시태그 검색 테스트 통과
- 프로필 조회 테스트 통과
- 성능 메트릭 출력

### Step 3: 통합 UI 실행

```bash
# 통합 Streamlit UI 실행
streamlit run app_unified.py
```

**기능:**
- YouTube 크롤링 (기존 기능)
- Instagram 해시태그 검색
- Instagram 프로필 조회
- 데이터 분석 및 다운로드

## 🎯 빠른 테스트

### 최소 테스트

```python
import asyncio
from instagram_crawler import InstagramCrawler

async def quick_test():
    async with InstagramCrawler() as crawler:
        posts = await crawler.search_hashtag("python", max_posts=3)
        print(f"✅ {len(posts)}개 게시물 검색 완료")

asyncio.run(quick_test())
```

## 🔧 문제 해결

### 문제 1: Playwright 설치 실패

```bash
# 해결 방법
python3 -m pip install --upgrade pip
python3 -m pip install playwright
python3 -m playwright install chromium
```

### 문제 2: 브라우저 실행 오류

```bash
# 해결 방법
playwright install-deps chromium
```

### 문제 3: 임포트 오류

```python
# 해결 방법: 경로 확인
import sys
print(sys.path)

# 필요시 경로 추가
sys.path.append('/Users/chunghyo/youtube_crawler-1')
```

## 📊 성능 최적화

### 캐시 활용

```python
config = ConfigManager()
config.update({
    'cache_enabled': True  # 캐시 활성화
})
```

### Rate Limiting

```python
# 요청 간격 조절
config.update({
    'wait_time': 3.0  # 3초 대기
})
```

## 🎨 UI 사용법

### Instagram 해시태그 검색

1. `app_unified.py` 실행
2. 플랫폼에서 "Instagram" 선택
3. "해시태그 검색" 탭 클릭
4. 해시태그 입력 (예: "python")
5. "해시태그 검색" 버튼 클릭

### Instagram 프로필 조회

1. "프로필 조회" 탭 클릭
2. 사용자명 입력 (예: "instagram")
3. "프로필 조회" 버튼 클릭

## 📈 향후 개선 계획

### 단기 (1주일)
- [ ] Graph API 지원 추가
- [ ] 배치 처리 기능
- [ ] 에러 처리 강화

### 중기 (1개월)
- [ ] dev-agent-kit 통합
- [ ] 데이터베이스 저장
- [ ] 스케줄링 기능

### 장기 (3개월)
- [ ] 다중 플랫폼 통합
- [ ] 실시간 모니터링
- [ ] API 서버 구축

## 🔗 관련 파일

- `instagram_crawler.py` - Instagram 크롤러 구현
- `app_unified.py` - 통합 UI
- `test_instagram.py` - 테스트 스크립트
- `setup_instagram.sh` - 설치 스크립트
- `INTEGRATION_GUIDE.md` - 통합 가이드
- `INSTAGRAM_SETUP.md` - 설정 가이드

## 💡 팁

1. **첫 실행 시**: 헤드리스 모드를 `False`로 설정하여 브라우저 동작 확인
2. **프로덕션**: 헤드리스 모드를 `True`로 설정하여 성능 향상
3. **디버깅**: 로그 레벨을 `DEBUG`로 설정하여 상세 정보 확인

---

**준비 완료!** 이제 `./setup_instagram.sh`를 실행하여 시작하세요! 🚀

