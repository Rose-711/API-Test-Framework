"""
全局 Fixtures — 所有测试模块共享
"""
import pytest


@pytest.fixture(scope="session", autouse=True)
def setup_teardown():
    """全局setup/teardown — 在所有测试前后执行"""
    print("\n" + "=" * 60)
    print("[START] Test session started")
    print("=" * 60)
    yield
    print("=" * 60)
    print("[END] Test session finished")
    print("=" * 60)
