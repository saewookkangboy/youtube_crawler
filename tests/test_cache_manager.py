"""
CacheManager 단위 테스트
"""
import pytest
import os
import time
from youtube_crawler import CacheManager


class TestCacheManager:
    """CacheManager 테스트 클래스"""
    
    def test_cache_initialization(self):
        """캐시 초기화 테스트"""
        cache = CacheManager(cache_dir="test_cache")
        assert os.path.exists("test_cache")
        cache.clear()
    
    def test_cache_set_get(self):
        """캐시 저장 및 조회 테스트"""
        cache = CacheManager(cache_dir="test_cache")
        
        # 데이터 저장
        test_data = {"key": "value", "number": 123}
        cache_key = cache._get_cache_key("test_key")
        cache.set(cache_key, test_data)
        
        # 데이터 조회
        retrieved_data = cache.get(cache_key)
        assert retrieved_data == test_data
        
        cache.clear()
    
    def test_cache_miss(self):
        """캐시 미스 테스트"""
        cache = CacheManager(cache_dir="test_cache")
        
        # 존재하지 않는 키 조회
        result = cache.get("non_existent_key")
        assert result is None
        
        cache.clear()
    
    def test_cache_stats(self):
        """캐시 통계 테스트"""
        cache = CacheManager(cache_dir="test_cache")
        
        # 초기 통계
        stats = cache.get_stats()
        assert 'hits' in stats
        assert 'misses' in stats
        assert 'hit_rate' in stats
        
        cache.clear()


if __name__ == '__main__':
    pytest.main([__file__, '-v'])

