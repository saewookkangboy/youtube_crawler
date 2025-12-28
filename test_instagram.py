"""
Instagram 크롤러 테스트 스크립트
"""
import asyncio
import sys
from instagram_crawler import InstagramCrawler
from youtube_crawler import ConfigManager

async def test_hashtag_search():
    """해시태그 검색 테스트 (개선 버전)"""
    print("=" * 60)
    print("🧪 Instagram 크롤러 테스트 (개선 버전 2.0)")
    print("=" * 60)
    
    config = ConfigManager()
    config.update({
        'headless': False,  # 디버깅을 위해 False로 설정
        'cache_enabled': True,
        'retry_count': 5,
        'wait_time': 2.0
        # 선택적: 로그인 정보 (필요시)
        # 'instagram_username': 'your_username',
        # 'instagram_password': 'your_password'
    })
    
    try:
        async with InstagramCrawler(config=config) as crawler:
            print("\n1️⃣ 해시태그 검색 테스트")
            print("-" * 60)
            
            hashtag = "python"
            print(f"검색 해시태그: #{hashtag}")
            
            posts = await crawler.search_hashtag(hashtag, max_posts=10, scroll_count=5)
            
            if posts:
                print(f"✅ {len(posts)}개의 게시물을 찾았습니다!")
                print("\n📋 검색 결과:")
                for i, post in enumerate(posts[:3], 1):
                    print(f"   {i}. {post.get('url', 'N/A')}")
            else:
                print("⚠️ 게시물을 찾을 수 없습니다.")
            
            print("\n2️⃣ 프로필 조회 테스트")
            print("-" * 60)
            
            username = "instagram"
            print(f"조회 사용자명: @{username}")
            
            profile = await crawler.get_profile_info(username)
            
            if profile and 'error' not in profile:
                print("✅ 프로필 정보를 가져왔습니다!")
                print(f"   - 사용자명: {profile.get('username', 'N/A')}")
                print(f"   - 전체 이름: {profile.get('full_name', 'N/A')}")
                print(f"   - 팔로워: {profile.get('followers', 'N/A')}")
                print(f"   - 팔로잉: {profile.get('following', 'N/A')}")
                print(f"   - 게시물: {profile.get('posts_count', 'N/A')}")
                print(f"   - 인증됨: {profile.get('is_verified', False)}")
                print(f"   - 비공개: {profile.get('is_private', False)}")
                if profile.get('bio'):
                    print(f"   - 바이오: {profile.get('bio', '')[:50]}...")
            else:
                print(f"⚠️ 프로필을 찾을 수 없습니다: {profile.get('error', 'Unknown')}")
            
            print("\n3️⃣ 성능 메트릭")
            print("-" * 60)
            
            metrics = crawler.get_performance_metrics()
            print(f"총 실행 시간: {metrics.get('total_time', 0):.2f}초")
            print(f"작업 수: {len(metrics.get('operation_counts', {}))}")
            
            print("\n✅ 테스트 완료!")
            
    except ImportError as e:
        print(f"❌ 모듈 임포트 오류: {e}")
        print("\n💡 해결 방법:")
        print("   1. pip install playwright")
        print("   2. playwright install chromium")
        sys.exit(1)
    except Exception as e:
        print(f"❌ 테스트 중 오류 발생: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(test_hashtag_search())

