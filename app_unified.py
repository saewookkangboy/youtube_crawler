"""
통합 소셜 미디어 크롤러 - YouTube + Instagram
Streamlit 기반 웹 인터페이스
"""
import streamlit as st
import pandas as pd
import asyncio
import os
import sys
from datetime import datetime
from typing import List, Dict, Optional, Any

# YouTube 크롤러
from youtube_crawler import YouTubeCrawler, ConfigManager

# Instagram 크롤러 (선택적 임포트)
try:
    from instagram_crawler import InstagramCrawler
    INSTAGRAM_AVAILABLE = True
except ImportError:
    INSTAGRAM_AVAILABLE = False
    st.warning("⚠️ Instagram 크롤러를 사용하려면 `pip install playwright`를 실행하세요.")

# 기존 app.py의 유틸리티 재사용
from app import (
    PerformanceMonitor, HistoryManager, CacheManager,
    perform_keyword_analysis, perform_basic_keyword_analysis
)

# 페이지 설정
st.set_page_config(
    page_title="소셜 미디어 크롤러",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Next-Drupal Marketing 디자인
st.markdown("""
<style>
    /* ============================================
       Next-Drupal Marketing 디자인 시스템
       참고: https://github.com/chapter-three/next-drupal/tree/main/examples/example-marketing
       ============================================ */
    
    /* 기본 리셋 */
    * {
        box-sizing: border-box;
    }
    
    /* 전체 페이지 - 마케팅 사이트 스타일 */
    .main {
        background: #fafafa;
        padding: 0;
        min-height: 100vh;
        font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Helvetica Neue', Arial, sans-serif;
        color: #1a1a1a;
        line-height: 1.75;
    }
    
    /* 스크롤바 - 미니멀 */
    ::-webkit-scrollbar {
        width: 6px;
    }
    
    ::-webkit-scrollbar-track {
        background: #f5f5f5;
    }
    
    ::-webkit-scrollbar-thumb {
        background: #d0d0d0;
        border-radius: 3px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #b0b0b0;
    }
    
    /* 헤더 - 마케팅 사이트 타이포그래피 */
    .main-header {
        font-size: 3.5rem;
        font-weight: 700;
        color: #1a1a1a;
        text-align: center;
        margin: 4rem 0 1rem 0;
        letter-spacing: -0.04em;
        line-height: 1.1;
    }
    
    /* 버튼 - CTA 스타일 */
    .stButton > button {
        background: #0066cc;
        border: none;
        border-radius: 6px;
        padding: 0.875rem 2rem;
        font-weight: 600;
        color: #ffffff;
        transition: all 0.2s ease;
        width: 100%;
        font-size: 1rem;
        letter-spacing: 0.01em;
        box-shadow: 0 2px 4px rgba(0, 102, 204, 0.2);
    }
    
    .stButton > button:hover {
        background: #0052a3;
        transform: translateY(-1px);
        box-shadow: 0 4px 8px rgba(0, 102, 204, 0.3);
    }
    
    .stButton > button:active {
        background: #004080;
        transform: translateY(0);
    }
    
    /* 입력 필드 - 마케팅 스타일 */
    .stTextInput > div > div > input,
    .stNumberInput > div > div > input,
    .stDateInput > div > div > input,
    .stTextArea > div > div > textarea {
        border-radius: 6px;
        border: 1px solid #d0d0d0;
        transition: all 0.2s ease;
        background: #ffffff;
        padding: 0.875rem 1rem;
        font-size: 1rem;
        font-weight: 400;
    }
    
    .stTextInput > div > div > input:focus,
    .stNumberInput > div > div > input:focus,
    .stDateInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: #0066cc;
        outline: none;
        box-shadow: 0 0 0 3px rgba(0, 102, 204, 0.1);
    }
    
    /* 탭 - 마케팅 스타일 */
    .stTabs > div > div > div > div {
        border: none;
        background: transparent;
        border-bottom: 2px solid transparent;
        border-radius: 0;
        padding: 0.75rem 1.5rem;
        font-weight: 500;
        transition: all 0.2s ease;
    }
    
    .stTabs > div > div > div > div[aria-selected="true"] {
        border-bottom-color: #0066cc;
        background: transparent;
        color: #0066cc;
    }
    
    .stTabs > div > div > div > div:hover {
        color: #0066cc;
    }
    
    /* 반응형 - 태블릿 */
    @media (max-width: 768px) {
        .main-header {
            font-size: 2.5rem;
            margin: 3rem 0 1rem 0;
        }
        
        .stButton > button {
            padding: 0.875rem 1.5rem;
            min-height: 44px;
        }
        
        [data-testid="column"] {
            width: 100% !important;
            margin-bottom: 1rem;
        }
    }
    
    /* 반응형 - 모바일 */
    @media (max-width: 480px) {
        .main-header {
            font-size: 2rem;
            margin: 2rem 0 1rem 0;
        }
        
        .stButton > button {
            padding: 0.75rem 1.25rem;
            min-height: 48px;
            font-size: 0.95rem;
        }
        
        .main .block-container {
            padding: 1rem;
        }
    }
    
    /* 접근성 */
    @media (prefers-reduced-motion: reduce) {
        * {
            animation: none !important;
            transition: none !important;
        }
    }
    
    /* 다크 모드 - 마케팅 스타일 */
    @media (prefers-color-scheme: dark) {
        .main {
            background: #1a1a1a;
            color: #e5e5e5;
        }
        
        .main-header {
            color: #ffffff;
        }
        
        .stButton > button {
            background: #0066cc;
            color: #ffffff;
        }
        
        .stButton > button:hover {
            background: #0052a3;
        }
        
        .stTextInput > div > div > input,
        .stNumberInput > div > div > input,
        .stDateInput > div > div > input,
        .stTextArea > div > div > textarea {
            background: #2a2a2a;
            border-color: #404040;
            color: #e5e5e5;
        }
        
        .stTextInput > div > div > input:focus,
        .stNumberInput > div > div > input:focus,
        .stDateInput > div > div > input:focus,
        .stTextArea > div > div > textarea:focus {
            border-color: #0066cc;
        }
    }
</style>
""", unsafe_allow_html=True)


def main():
    """메인 함수"""
    # 헤더
    st.markdown('<h1 class="main-header">🌐 소셜 미디어 크롤러</h1>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; color: #4a5568; font-size: 1.1rem; margin-bottom: 2rem;">YouTube & Instagram 데이터 수집 서비스</p>', unsafe_allow_html=True)
    
    # 플랫폼 선택
    platform = st.radio(
        "플랫폼 선택",
        ["YouTube", "Instagram"] if INSTAGRAM_AVAILABLE else ["YouTube"],
        horizontal=True,
        help="데이터를 수집할 플랫폼을 선택하세요"
    )
    
    # YouTube 크롤링
    if platform == "YouTube":
        st.info("📺 YouTube 크롤링 기능은 기존 app.py를 사용하세요.")
        st.markdown("""
        ### YouTube 크롤러 사용 방법
        
        1. **키워드 기반 크롤링**: 여러 키워드로 영상 검색
        2. **영상 ID 댓글 추출**: 특정 영상의 댓글 수집
        3. **데이터 분석**: 키워드 분석 및 감정 분석
        
        기존 `app.py`를 실행하거나 아래 버튼을 클릭하세요.
        """)
        
        if st.button("📺 YouTube 크롤러 열기", type="primary"):
            st.info("`streamlit run app.py` 명령으로 실행하세요.")
    
    # Instagram 크롤링
    elif platform == "Instagram" and INSTAGRAM_AVAILABLE:
        st.markdown("### 📸 Instagram 크롤링")
        
        # 탭 생성
        tab1, tab2, tab3 = st.tabs(["🔍 해시태그 검색", "👤 프로필 조회", "📊 데이터 분석"])
        
        with tab1:
            st.markdown("#### 해시태그로 게시물 검색")
            
            col1, col2 = st.columns([2, 1])
            with col1:
                hashtag = st.text_input(
                    "해시태그 입력",
                    placeholder="python",
                    help="검색할 해시태그를 입력하세요 (예: python, machinelearning)"
                )
            with col2:
                max_posts = st.number_input(
                    "최대 게시물 수",
                    min_value=1,
                    max_value=50,
                    value=20,
                    help="수집할 최대 게시물 수"
                )
            
            if st.button("🔍 해시태그 검색", type="primary", use_container_width=True):
                if not hashtag:
                    st.error("❌ 해시태그를 입력해주세요.")
                else:
                    with st.spinner(f"🔍 '{hashtag}' 해시태그 검색 중..."):
                        try:
                            async def search_hashtag():
                                config = ConfigManager()
                                config.update({
                                    'headless': True,
                                    'cache_enabled': True
                                })
                                
                                async with InstagramCrawler(config=config) as crawler:
                                    posts = await crawler.search_hashtag(
                                        hashtag.replace('#', ''),
                                        max_posts=max_posts
                                    )
                                    return posts
                            
                            posts = asyncio.run(search_hashtag())
                            
                            if posts:
                                st.success(f"✅ {len(posts)}개의 게시물을 찾았습니다!")
                                
                                # 결과 표시
                                df = pd.DataFrame(posts)
                                st.dataframe(df, use_container_width=True)
                                
                                # 세션에 저장
                                st.session_state.instagram_posts = posts
                                st.session_state.instagram_hashtag = hashtag
                                
                                # 다운로드 버튼
                                csv = df.to_csv(index=False, encoding='utf-8-sig')
                                st.download_button(
                                    label="📥 CSV 다운로드",
                                    data=csv,
                                    file_name=f"instagram_{hashtag}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                                    mime="text/csv"
                                )
                            else:
                                st.warning("⚠️ 게시물을 찾을 수 없습니다.")
                                
                        except Exception as e:
                            st.error(f"❌ 오류 발생: {str(e)}")
                            st.info("💡 Instagram 크롤러가 제대로 설치되었는지 확인하세요: `pip install playwright && playwright install chromium`")
        
        with tab2:
            st.markdown("#### 사용자 프로필 정보 조회")
            
            username = st.text_input(
                "사용자명 입력",
                placeholder="instagram",
                help="조회할 Instagram 사용자명을 입력하세요"
            )
            
            if st.button("👤 프로필 조회", type="primary", use_container_width=True):
                if not username:
                    st.error("❌ 사용자명을 입력해주세요.")
                else:
                    with st.spinner(f"👤 '{username}' 프로필 조회 중..."):
                        try:
                            async def get_profile():
                                config = ConfigManager()
                                config.update({
                                    'headless': True,
                                    'cache_enabled': True
                                })
                                
                                async with InstagramCrawler(config=config) as crawler:
                                    profile = await crawler.get_profile_info(username)
                                    return profile
                            
                            profile = asyncio.run(get_profile())
                            
                            if profile and 'error' not in profile:
                                st.success("✅ 프로필 정보를 가져왔습니다!")
                                
                                # 프로필 정보 표시
                                col1, col2 = st.columns([1, 2])
                                
                                with col1:
                                    if profile.get('profile_pic'):
                                        st.image(profile['profile_pic'], width=200)
                                
                                with col2:
                                    st.markdown(f"### @{profile.get('username', username)}")
                                    if profile.get('bio'):
                                        st.markdown(f"**소개**: {profile['bio']}")
                                    
                                    col_stats = st.columns(3)
                                    with col_stats[0]:
                                        st.metric("게시물", profile.get('posts_count', 'N/A'))
                                    with col_stats[1]:
                                        st.metric("팔로워", profile.get('followers', 'N/A'))
                                    with col_stats[2]:
                                        st.metric("팔로잉", profile.get('following', 'N/A'))
                                
                                # 세션에 저장
                                st.session_state.instagram_profile = profile
                                
                                # JSON 다운로드
                                import json
                                json_data = json.dumps(profile, ensure_ascii=False, indent=2)
                                st.download_button(
                                    label="📥 JSON 다운로드",
                                    data=json_data,
                                    file_name=f"instagram_profile_{username}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                                    mime="application/json"
                                )
                            else:
                                st.error(f"❌ 프로필을 찾을 수 없습니다: {profile.get('error', 'Unknown error')}")
                                
                        except Exception as e:
                            st.error(f"❌ 오류 발생: {str(e)}")
        
        with tab3:
            st.markdown("#### 수집된 데이터 분석")
            
            if 'instagram_posts' in st.session_state:
                st.success(f"✅ '{st.session_state.instagram_hashtag}' 해시태그 검색 결과 분석")
                
                posts = st.session_state.get('instagram_posts', [])
                st.metric("수집된 게시물", len(posts))
                
                # 통계 정보
                if posts:
                    df = pd.DataFrame(posts)
                    st.dataframe(df.head(10), use_container_width=True)
            else:
                st.info("💡 먼저 해시태그 검색 또는 프로필 조회를 수행하세요.")
    
    # Instagram이 사용 불가능한 경우
    elif platform == "Instagram" and not INSTAGRAM_AVAILABLE:
        st.error("❌ Instagram 크롤러를 사용할 수 없습니다.")
        st.markdown("""
        ### 설치 방법
        
        1. **Playwright 설치**:
        ```bash
        pip install playwright
        ```
        
        2. **브라우저 설치**:
        ```bash
        playwright install chromium
        ```
        
        3. **재시작**:
        ```bash
        streamlit run app_unified.py
        ```
        """)


if __name__ == "__main__":
    main()

