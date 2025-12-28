"""
ConfigManager 단위 테스트
"""
import pytest
import os
from youtube_crawler import ConfigManager


class TestConfigManager:
    """ConfigManager 테스트 클래스"""
    
    def test_config_initialization(self):
        """설정 초기화 테스트"""
        config = ConfigManager()
        assert config.get('max_workers') == 6
        assert config.get('timeout') == 30
        assert config.get('cache_enabled') is True
    
    def test_config_validation_max_workers(self):
        """max_workers 검증 테스트"""
        config = ConfigManager()
        
        # 유효한 값
        config.set('max_workers', 4)
        assert config.get('max_workers') == 4
        
        # 범위 초과
        with pytest.raises(ValueError, match="최대"):
            config.set('max_workers', 10)
        
        # 범위 미만
        with pytest.raises(ValueError, match="최소"):
            config.set('max_workers', 0)
    
    def test_config_validation_timeout(self):
        """timeout 검증 테스트"""
        config = ConfigManager()
        
        # 유효한 값
        config.set('timeout', 20)
        assert config.get('timeout') == 20
        
        # 범위 초과
        with pytest.raises(ValueError):
            config.set('timeout', 500)
        
        # 범위 미만
        with pytest.raises(ValueError):
            config.set('timeout', 3)
    
    def test_config_validation_encoding(self):
        """excel_encoding 검증 테스트"""
        config = ConfigManager()
        
        # 유효한 인코딩
        config.set('excel_encoding', 'utf-8-sig')
        assert config.get('excel_encoding') == 'utf-8-sig'
        
        # 유효하지 않은 인코딩
        with pytest.raises(ValueError, match="excel_encoding"):
            config.set('excel_encoding', 'invalid-encoding')
    
    def test_config_update_validation(self):
        """설정 업데이트 검증 테스트"""
        config = ConfigManager()
        original_max_workers = config.get('max_workers')
        
        # 유효한 업데이트
        config.update({'max_workers': 5, 'timeout': 25})
        assert config.get('max_workers') == 5
        assert config.get('timeout') == 25
        
        # 유효하지 않은 업데이트 (원래 값으로 복원)
        with pytest.raises(ValueError):
            config.update({'max_workers': 20})
        assert config.get('max_workers') == 5  # 이전 유효한 값 유지


if __name__ == '__main__':
    pytest.main([__file__, '-v'])

