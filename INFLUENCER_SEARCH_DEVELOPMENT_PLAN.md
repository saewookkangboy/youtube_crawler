# 인플루언서 검색 시스템 확장 개발 계획

## 개요
Google 스프레드시트의 키워드를 기반으로 인스타그램과 유튜브의 인플루언서를 검색하고 리스트로 추출하는 시스템을 dev-agent-kit의 ROLE 시스템을 활용하여 개발합니다.

## 1. ROLE 시스템 확장

### 1.1 새로운 Role 추가: `influencer-researcher`

**위치**: `dev-agent-kit/src/modules/roles/index.js`

```javascript
'influencer-researcher': {
  name: 'Influencer Researcher',
  description: '인플루언서 리서치 및 분석',
  responsibilities: [
    '키워드 기반 인플루언서 검색',
    '인스타그램 인플루언서 데이터 수집',
    '유튜브 인플루언서 데이터 수집',
    '인플루언서 프로필 분석',
    '데이터 정제 및 리스트 생성',
    'Google Sheets 연동 및 데이터 동기화'
  ],
  tools: [
    'Instagram Basic Display API',
    'Instagram Graph API',
    'YouTube Data API v3',
    'Google Sheets API',
    'Puppeteer/Playwright',
    'Selenium',
    'BeautifulSoup',
    'Scrapy'
  ],
  permissions: ['read', 'research', 'analyze', 'export']
}
```

### 1.2 Role별 작업 분담

- **influencer-researcher**: 메인 리서치 역할
- **backend**: API 통합 및 데이터 처리
- **pm**: 프로젝트 관리 및 일정 조율
- **marketing**: 마케팅 인사이트 분석

## 2. 새로운 모듈 개발

### 2.1 Instagram 모듈
**위치**: `dev-agent-kit/src/modules/influencer-search/instagram/index.js`

**주요 기능**:
- Instagram Basic Display API 통합
- Instagram Graph API 통합 (비즈니스 계정)
- 해시태그 기반 검색
- 사용자 프로필 크롤링
- 팔로워 수, 게시물 수, 참여율 수집
- 프로필 정보 추출 (이름, 바이오, 링크 등)

**데이터 구조**:
```json
{
  "username": "influencer_username",
  "full_name": "Full Name",
  "biography": "Bio text",
  "follower_count": 100000,
  "following_count": 500,
  "media_count": 500,
  "engagement_rate": 3.5,
  "profile_picture_url": "https://...",
  "external_url": "https://...",
  "is_verified": true,
  "is_business_account": true,
  "category": "Beauty",
  "keywords_matched": ["#韓国整形", "#한국성형"],
  "last_updated": "2025-01-XX"
}
```

### 2.2 YouTube 모듈
**위치**: `dev-agent-kit/src/modules/influencer-search/youtube/index.js`

**주요 기능**:
- YouTube Data API v3 통합
- 키워드 기반 채널 검색
- 채널 통계 수집 (구독자, 조회수, 동영상 수)
- 최근 동영상 분석
- 댓글 및 참여율 분석
- 채널 카테고리 분류

**데이터 구조**:
```json
{
  "channel_id": "UC...",
  "channel_name": "Channel Name",
  "custom_url": "@channelname",
  "subscriber_count": 1000000,
  "video_count": 500,
  "total_views": 50000000,
  "average_views": 100000,
  "engagement_rate": 2.5,
  "thumbnail_url": "https://...",
  "description": "Channel description",
  "country": "KR",
  "keywords_matched": ["#韓国整形", "#한국성형"],
  "category": "Beauty & Lifestyle",
  "last_updated": "2025-01-XX"
}
```

### 2.3 Keyword Manager 모듈
**위치**: `dev-agent-kit/src/modules/influencer-search/keyword-manager/index.js`

**주요 기능**:
- Google Sheets에서 키워드 읽기
- 키워드 카테고리 분류
- 키워드 정규화 및 정제
- 다국어 키워드 매핑 (일본어 ↔ 한국어)
- 키워드 우선순위 관리

**데이터 구조**:
```json
{
  "categories": {
    "성형미용": {
      "keywords": ["#韓国整形", "#한국성형", "#美容整形"],
      "priority": "high"
    },
    "여행": {
      "keywords": ["#韓国旅行", "#한국여행", "#ソウル旅行"],
      "priority": "medium"
    }
  }
}
```

### 2.4 Data Exporter 모듈
**위치**: `dev-agent-kit/src/modules/influencer-search/exporter/index.js`

**주요 기능**:
- JSON 형식으로 데이터 내보내기
- CSV 형식으로 데이터 내보내기
- Excel 형식으로 데이터 내보내기
- Google Sheets에 직접 업로드
- 데이터 필터링 및 정렬
- 중복 제거

## 3. CLI 명령어 추가

**위치**: `dev-agent-kit/bin/cli.js`

### 3.1 기본 명령어 구조

```bash
# 인플루언서 검색 명령어
dev-agent influencer
  ├── search
  │   ├── instagram --keywords "키워드1,키워드2"
  │   ├── youtube --keywords "키워드1,키워드2"
  │   └── all --keywords "키워드1,키워드2"
  ├── list
  │   ├── instagram
  │   ├── youtube
  │   └── all
  ├── export
  │   ├── json --output ./output.json
  │   ├── csv --output ./output.csv
  │   ├── excel --output ./output.xlsx
  │   └── sheets --spreadsheet-id "ID"
  └── sync
      └── keywords --spreadsheet-id "ID"
```

### 3.2 사용 예시

```bash
# Role 설정
dev-agent role set --role influencer-researcher

# Google Sheets에서 키워드 동기화
dev-agent influencer sync keywords --spreadsheet-id "1OYYGr6E4zpWXI4Q-Kf-MqSGvmcZSZGqdVmPlJPh7qAs"

# 인스타그램 인플루언서 검색
dev-agent influencer search instagram --keywords "#韓国整形,#한국성형" --limit 50

# 유튜브 인플루언서 검색
dev-agent influencer search youtube --keywords "#韓国整形,#한국성형" --limit 50

# 전체 플랫폼 검색
dev-agent influencer search all --keywords "#韓国整形" --limit 100

# 검색 결과 리스트 조회
dev-agent influencer list all

# 데이터 내보내기
dev-agent influencer export json --output ./influencers.json
dev-agent influencer export csv --output ./influencers.csv
dev-agent influencer export excel --output ./influencers.xlsx

# Google Sheets에 업로드
dev-agent influencer export sheets --spreadsheet-id "1OYYGr6E4zpWXI4Q-Kf-MqSGvmcZSZGqdVmPlJPh7qAs"
```

## 4. 데이터 저장 구조

### 4.1 로컬 저장소 구조

```
.project-data/
├── influencer-search/
│   ├── instagram/
│   │   ├── influencers.json
│   │   ├── cache/
│   │   │   └── {username}.json
│   │   └── search-history.json
│   ├── youtube/
│   │   ├── channels.json
│   │   ├── cache/
│   │   │   └── {channel_id}.json
│   │   └── search-history.json
│   ├── keywords/
│   │   ├── keywords.json
│   │   └── categories.json
│   └── exports/
│       ├── {timestamp}_influencers.json
│       ├── {timestamp}_influencers.csv
│       └── {timestamp}_influencers.xlsx
```

### 4.2 데이터 스키마

**Instagram Influencer**:
```json
{
  "id": "unique_id",
  "platform": "instagram",
  "username": "username",
  "full_name": "Full Name",
  "biography": "Bio",
  "follower_count": 100000,
  "following_count": 500,
  "media_count": 500,
  "engagement_rate": 3.5,
  "profile_picture_url": "https://...",
  "external_url": "https://...",
  "is_verified": true,
  "is_business_account": true,
  "category": "Beauty",
  "keywords_matched": ["#韓国整形", "#한국성형"],
  "search_date": "2025-01-XX",
  "last_updated": "2025-01-XX"
}
```

**YouTube Channel**:
```json
{
  "id": "unique_id",
  "platform": "youtube",
  "channel_id": "UC...",
  "channel_name": "Channel Name",
  "custom_url": "@channelname",
  "subscriber_count": 1000000,
  "video_count": 500,
  "total_views": 50000000,
  "average_views": 100000,
  "engagement_rate": 2.5,
  "thumbnail_url": "https://...",
  "description": "Description",
  "country": "KR",
  "keywords_matched": ["#韓国整形", "#한국성형"],
  "category": "Beauty & Lifestyle",
  "search_date": "2025-01-XX",
  "last_updated": "2025-01-XX"
}
```

## 5. API 통합 포인트

### 5.1 Instagram API

**필요한 API**:
- Instagram Basic Display API (개인 계정)
- Instagram Graph API (비즈니스 계정, 더 많은 데이터)

**인증 방식**:
- OAuth 2.0
- Long-lived Access Token

**제한사항**:
- API 호출 제한 (시간당 200회)
- 비즈니스 계정만 Graph API 사용 가능
- 해시태그 검색은 Graph API 필요

**대안**:
- 웹 크롤링 (Puppeteer/Playwright)
- 서드파티 API (Apify, ScraperAPI)

### 5.2 YouTube API

**필요한 API**:
- YouTube Data API v3

**인증 방식**:
- OAuth 2.0
- API Key

**주요 엔드포인트**:
- `search.list`: 채널 검색
- `channels.list`: 채널 정보 조회
- `videos.list`: 동영상 정보 조회

**제한사항**:
- 일일 할당량: 10,000 units
- 검색 쿼리당 1 unit
- 채널 정보 조회: 1 unit

### 5.3 Google Sheets API

**필요한 API**:
- Google Sheets API v4

**인증 방식**:
- OAuth 2.0
- Service Account

**주요 기능**:
- 스프레드시트 읽기
- 시트에 데이터 쓰기
- 시트 형식 지정

## 6. 크롤링 전략 (API 제한 시)

### 6.1 Instagram 크롤링

**도구**:
- Puppeteer (Headless Chrome)
- Playwright
- Selenium

**전략**:
- 해시태그 페이지 크롤링
- 사용자 프로필 페이지 크롤링
- 게시물 데이터 수집
- Rate limiting 준수

**주의사항**:
- Instagram의 로봇 차단 정책
- IP 차단 방지
- User-Agent 로테이션
- 요청 간격 조절

### 6.2 YouTube 크롤링

**도구**:
- YouTube Data API 우선 사용
- API 제한 시 웹 크롤링 보조

**전략**:
- 검색 결과 페이지 크롤링
- 채널 페이지 크롤링
- 동영상 페이지 크롤링

## 7. 캐싱 및 성능 최적화

### 7.1 캐싱 전략

- 인플루언서 프로필 캐싱 (24시간)
- 검색 결과 캐싱 (1시간)
- 키워드 목록 캐싱 (6시간)

### 7.2 배치 처리

- 여러 키워드 동시 검색
- 병렬 API 호출
- 결과 통합 및 중복 제거

### 7.3 데이터베이스 (선택사항)

- SQLite (로컬 개발)
- PostgreSQL (프로덕션)
- MongoDB (유연한 스키마)

## 8. 보안 및 인증

### 8.1 API 키 관리

**dev-agent-kit의 api-key-manager 활용**:
```bash
# Instagram API 키 저장
dev-agent api-key set instagram-basic-display -k "access_token"

# Instagram Graph API 키 저장
dev-agent api-key set instagram-graph -k "access_token"

# YouTube API 키 저장
dev-agent api-key set youtube-data-api -k "API_KEY"

# Google Sheets API 키 저장
dev-agent api-key set google-sheets -k "credentials.json"
```

### 8.2 환경 변수

```env
INSTAGRAM_ACCESS_TOKEN=...
INSTAGRAM_APP_ID=...
INSTAGRAM_APP_SECRET=...
YOUTUBE_API_KEY=...
GOOGLE_SHEETS_CREDENTIALS=...
GOOGLE_SHEETS_SPREADSHEET_ID=...
```

## 9. 에러 처리 및 로깅

### 9.1 에러 처리

- API 호출 실패 시 재시도 (Exponential Backoff)
- Rate limit 도달 시 대기
- 네트워크 오류 처리
- 데이터 검증 및 정제

### 9.2 로깅

- 검색 진행 상황 로깅
- 에러 로깅
- 성능 메트릭 수집
- 검색 히스토리 저장

## 10. 테스트 전략

### 10.1 단위 테스트

- 각 모듈별 단위 테스트
- API 호출 모킹
- 데이터 변환 테스트

### 10.2 통합 테스트

- 전체 워크플로우 테스트
- 실제 API 호출 테스트 (제한적)
- 데이터 내보내기 테스트

### 10.3 E2E 테스트

- CLI 명령어 테스트
- Google Sheets 연동 테스트

## 11. 문서화

### 11.1 API 문서

- 각 모듈의 API 문서
- 사용 예시
- 에러 코드 설명

### 11.2 사용 가이드

- 초기 설정 가이드
- API 키 발급 가이드
- 사용 예시

### 11.3 트러블슈팅

- 일반적인 문제 해결
- API 제한 해결 방법
- 크롤링 차단 해결 방법

## 12. 개발 단계별 계획

### Phase 1: 기본 구조 설정
1. 새로운 Role 추가 (`influencer-researcher`)
2. 모듈 디렉토리 구조 생성
3. 기본 CLI 명령어 추가
4. 데이터 저장 구조 설정

### Phase 2: 키워드 관리
1. Google Sheets API 연동
2. 키워드 읽기 및 파싱
3. 키워드 카테고리 분류
4. 키워드 동기화 기능

### Phase 3: Instagram 통합
1. Instagram API 통합 (또는 크롤링)
2. 해시태그 기반 검색
3. 프로필 데이터 수집
4. 데이터 정제 및 저장

### Phase 4: YouTube 통합
1. YouTube Data API 통합
2. 키워드 기반 채널 검색
3. 채널 통계 수집
4. 데이터 정제 및 저장

### Phase 5: 데이터 관리
1. 리스트 조회 기능
2. 필터링 및 정렬
3. 중복 제거
4. 데이터 업데이트

### Phase 6: 데이터 내보내기
1. JSON 내보내기
2. CSV 내보내기
3. Excel 내보내기
4. Google Sheets 업로드

### Phase 7: 최적화 및 개선
1. 캐싱 구현
2. 성능 최적화
3. 에러 처리 개선
4. 로깅 개선

### Phase 8: 테스트 및 문서화
1. 단위 테스트 작성
2. 통합 테스트 작성
3. 문서 작성
4. 사용 가이드 작성

## 13. 의존성 패키지

### 13.1 필수 패키지

```json
{
  "dependencies": {
    "axios": "^1.6.0",
    "googleapis": "^126.0.0",
    "puppeteer": "^21.0.0",
    "playwright": "^1.40.0",
    "cheerio": "^1.0.0",
    "xlsx": "^0.18.0",
    "csv-writer": "^1.6.0",
    "dotenv": "^16.3.0"
  }
}
```

### 13.2 개발 의존성

```json
{
  "devDependencies": {
    "vitest": "^1.0.0",
    "nock": "^13.4.0",
    "sinon": "^17.0.0"
  }
}
```

## 14. 확장 가능성

### 14.1 추가 플랫폼 지원

- TikTok
- Twitter/X
- Facebook
- LinkedIn

### 14.2 고급 분석 기능

- 인플루언서 스코어링
- 경쟁 분석
- 트렌드 분석
- ROI 예측

### 14.3 자동화 기능

- 정기적인 검색 스케줄링
- 자동 데이터 업데이트
- 알림 기능
- 리포트 자동 생성

## 15. 참고 자료

- [Instagram Basic Display API](https://developers.facebook.com/docs/instagram-basic-display-api)
- [Instagram Graph API](https://developers.facebook.com/docs/instagram-api)
- [YouTube Data API v3](https://developers.google.com/youtube/v3)
- [Google Sheets API](https://developers.google.com/sheets/api)
- [dev-agent-kit 문서](https://github.com/saewookkangboy/dev-agent-kit)

