"""
경로 설정 관리 모듈
하드코딩된 경로를 제거하고 중앙 집중식 경로 관리를 제공합니다.
"""
import os
from pathlib import Path
from typing import Optional


class PathConfig:
    """경로 설정 관리 클래스"""
    
    # 기본 디렉토리
    BASE_DIR = Path(__file__).parent.parent
    
    # 캐시 디렉토리
    CACHE_DIR = BASE_DIR / "cache"
    
    # 로그 디렉토리
    LOG_DIR = BASE_DIR / "logs"
    
    # 테스트 디렉토리
    TEST_DIR = BASE_DIR / "tests"
    
    # 테스트 캐시 디렉토리
    TEST_CACHE_DIR = BASE_DIR / "test_cache"
    
    @classmethod
    def ensure_dirs(cls) -> None:
        """필요한 디렉토리 생성"""
        cls.CACHE_DIR.mkdir(exist_ok=True)
        cls.LOG_DIR.mkdir(exist_ok=True)
        cls.TEST_DIR.mkdir(exist_ok=True)
    
    @classmethod
    def get_cache_path(cls, filename: str) -> Path:
        """캐시 파일 경로 반환"""
        return cls.CACHE_DIR / filename
    
    @classmethod
    def get_log_path(cls, filename: str = "youtube_crawler.log") -> Path:
        """로그 파일 경로 반환"""
        return cls.LOG_DIR / filename
    
    @classmethod
    def get_test_cache_path(cls, filename: str) -> Path:
        """테스트 캐시 파일 경로 반환"""
        return cls.TEST_CACHE_DIR / filename
    
    @classmethod
    def get_chromedriver_path(cls) -> Optional[str]:
        """ChromeDriver 경로 반환 (환경에 따라)"""
        # Streamlit Cloud 환경
        if os.environ.get('STREAMLIT_SERVER_RUN_ON_IP') or os.environ.get('STREAMLIT_SERVER_PORT'):
            return "/usr/bin/chromedriver"
        
        # 로컬 환경 (ChromeDriverManager 사용)
        return None
    
    @classmethod
    def get_chrome_binary_path(cls) -> Optional[str]:
        """Chrome 바이너리 경로 반환 (환경에 따라)"""
        # Streamlit Cloud 환경
        if os.environ.get('STREAMLIT_SERVER_RUN_ON_IP') or os.environ.get('STREAMLIT_SERVER_PORT'):
            return "/usr/bin/chromium"
        
        # 로컬 환경 (시스템 기본 경로 사용)
        return None

