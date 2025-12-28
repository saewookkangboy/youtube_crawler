# 🚀 빠른 시작 가이드

## ✅ 설치 완료 확인

모든 의존성이 설치되었습니다!

## 🎯 실행 방법

### 방법 1: 자동 실행 (가장 간단)

```bash
./run_unified.sh
```

이 스크립트는:
- 가상환경 자동 활성화
- 의존성 자동 확인
- Streamlit UI 자동 실행

### 방법 2: 수동 실행

```bash
# 1. 가상환경 활성화
source venv/bin/activate

# 2. UI 실행
streamlit run app_unified.py
```

### 방법 3: 테스트만 실행

```bash
source venv/bin/activate
python test_instagram.py
```

## 📱 UI 사용법

### 1. 플랫폼 선택
- **YouTube**: 기존 YouTube 크롤링 기능
- **Instagram**: 새로운 Instagram 크롤링 기능

### 2. Instagram 기능

#### 해시태그 검색
1. "Instagram" 플랫폼 선택
2. "해시태그 검색" 탭 클릭
3. 해시태그 입력 (예: "python")
4. "해시태그 검색" 버튼 클릭

#### 프로필 조회
1. "프로필 조회" 탭 클릭
2. 사용자명 입력 (예: "instagram")
3. "프로필 조회" 버튼 클릭

## 🔧 문제 해결

### 가상환경 활성화 오류

```bash
# 가상환경 재생성
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install playwright beautifulsoup4 requests
playwright install chromium
```

### 모듈 임포트 오류

```bash
# 가상환경 확인
which python  # venv/bin/python 이어야 함

# 의존성 재설치
pip install -r requirements.txt --force-reinstall
```

## 📊 기능 확인

### Instagram 크롤러 테스트

```bash
source venv/bin/activate
python test_instagram.py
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

## 💡 팁

1. **첫 실행**: 브라우저가 정상 작동하는지 확인
2. **캐시 활용**: 동일한 검색은 캐시에서 빠르게 로드
3. **Rate Limiting**: 요청 간격을 충분히 두세요 (2-3초)

---

**준비 완료!** `./run_unified.sh`를 실행하여 시작하세요! 🎉

