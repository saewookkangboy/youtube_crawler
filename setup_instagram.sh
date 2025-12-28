#!/bin/bash

# Instagram 크롤러 설치 스크립트

echo "📸 Instagram 크롤러 설치 시작"
echo "================================"

# Python 버전 확인
echo "1️⃣ Python 버전 확인..."
python3 --version

# Playwright 설치
echo ""
echo "2️⃣ Playwright 설치 중..."
python3 -m pip install playwright beautifulsoup4 requests

# Playwright 브라우저 설치
echo ""
echo "3️⃣ Playwright 브라우저 설치 중..."
python3 -m playwright install chromium

# 설치 확인
echo ""
echo "4️⃣ 설치 확인..."
python3 -c "import playwright; print('✅ Playwright 설치 완료')" 2>/dev/null || echo "❌ Playwright 설치 실패"

echo ""
echo "================================"
echo "✅ 설치 완료!"
echo ""
echo "다음 단계:"
echo "  1. 테스트 실행: python3 test_instagram.py"
echo "  2. UI 실행: streamlit run app_unified.py"
echo ""

