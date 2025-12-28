#!/bin/bash

# 통합 소셜 미디어 크롤러 실행 스크립트

echo "🌐 소셜 미디어 크롤러 실행"
echo "================================"

# 가상환경 확인
if [ ! -d "venv" ]; then
    echo "⚠️ 가상환경이 없습니다. 생성 중..."
    python3 -m venv venv
    source venv/bin/activate
    echo "📦 의존성 설치 중..."
    pip install -r requirements.txt -q
    pip install playwright beautifulsoup4 requests -q
    echo "🌐 Playwright 브라우저 설치 중..."
    playwright install chromium -q
else
    source venv/bin/activate
fi

# Instagram 크롤러 확인
python -c "from instagram_crawler import InstagramCrawler" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "⚠️ Instagram 크롤러를 사용할 수 없습니다."
    echo "📦 Instagram 의존성 설치 중..."
    pip install playwright beautifulsoup4 requests -q
    playwright install chromium -q
fi

echo ""
echo "🚀 Streamlit UI 실행 중..."
echo "📱 브라우저에서 http://localhost:8501 접속"
echo ""

streamlit run app_unified.py

