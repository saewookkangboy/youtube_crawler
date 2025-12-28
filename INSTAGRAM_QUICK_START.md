# 🚀 Instagram 크롤러 빠른 시작 가이드

## 📋 설치

### 1. 의존성 설치

```bash
# Playwright 설치
pip install playwright beautifulsoup4 requests

# Playwright 브라우저 설치
playwright install chromium
```

### 2. 기본 사용법

```python
import asyncio
from instagram_crawler import InstagramCrawler
from youtube_crawler import ConfigManager

async def main():
    # 설정
    config = ConfigManager()
    config.update({
        'headless': True,  # 헤드리스 모드
        'cache_enabled': True  # 캐시 활성화
    })
    
    # 크롤러 사용
    async with InstagramCrawler(config=config) as crawler:
        # 해시태그 검색
        posts = await crawler.search_hashtag("python", max_posts=20)
        print(f"검색된 게시물: {len(posts)}개")
        
        # 프로필 조회
        profile = await crawler.get_profile_info("instagram")
        print(f"팔로워: {profile.get('followers')}")
        
        # 게시물 상세 정보
        if posts:
            post_details = await crawler.get_post_details(posts[0]['url'])
            print(f"좋아요: {post_details.get('likes')}")

if __name__ == "__main__":
    asyncio.run(main())
```

### 3. Streamlit UI 통합

```python
# app_unified.py
import streamlit as st
import asyncio
from instagram_crawler import InstagramCrawler
from youtube_crawler import YouTubeCrawler

st.title("소셜 미디어 크롤러")

platform = st.selectbox("플랫폼 선택", ["YouTube", "Instagram"])

if platform == "Instagram":
    tab1, tab2 = st.tabs(["해시태그 검색", "프로필 조회"])
    
    with tab1:
        hashtag = st.text_input("해시태그 입력", placeholder="python")
        max_posts = st.number_input("최대 게시물 수", min_value=1, max_value=50, value=20)
        
        if st.button("검색"):
            async def search():
                async with InstagramCrawler() as crawler:
                    posts = await crawler.search_hashtag(hashtag, max_posts=max_posts)
                    return posts
            
            posts = asyncio.run(search())
            st.dataframe(posts)
    
    with tab2:
        username = st.text_input("사용자명 입력", placeholder="instagram")
        
        if st.button("조회"):
            async def get_profile():
                async with InstagramCrawler() as crawler:
                    return await crawler.get_profile_info(username)
            
            profile = asyncio.run(get_profile())
            st.json(profile)
```

## ⚙️ 설정 옵션

```python
from youtube_crawler import ConfigManager

config = ConfigManager()
config.update({
    'headless': True,           # 헤드리스 모드
    'cache_enabled': True,      # 캐시 활성화
    'retry_count': 3,           # 재시도 횟수
    'wait_time': 2.0,           # 대기 시간(초)
    'timeout': 30               # 타임아웃(초)
})
```

## 📊 데이터 구조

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

## ⚠️ 주의사항

1. **Rate Limiting**: 요청 간격을 충분히 두세요 (2-3초 권장)
2. **이용약관**: Instagram 이용약관을 준수하세요
3. **캐시 활용**: 동일한 데이터 재요청 시 캐시 사용
4. **에러 처리**: 네트워크 오류 시 자동 재시도

## 🔧 문제 해결

### 브라우저 설치 오류
```bash
playwright install chromium --with-deps
```

### 타임아웃 오류
```python
config.update({
    'timeout': 60  # 타임아웃 증가
})
```

### 메모리 부족
```python
config.update({
    'headless': True,  # 헤드리스 모드 사용
    'cache_enabled': True  # 캐시로 중복 요청 방지
})
```

