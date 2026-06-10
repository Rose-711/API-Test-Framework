"""配置管理 — 读取环境变量，统一管理测试配置"""
import os
from pathlib import Path

from dotenv import load_dotenv

# 加载 .env 文件
env_path = Path(__file__).parent.parent / ".env"
load_dotenv(env_path)


class Settings:
    """应用配置"""

    # 基础URL
    BASE_URL: str = os.getenv("BASE_URL", "https://jsonplaceholder.typicode.com")

    # 请求超时（秒）
    REQUEST_TIMEOUT: int = int(os.getenv("REQUEST_TIMEOUT", "15"))

    # 环境标识
    ENV: str = os.getenv("ENV", "test")

    # 请求头
    HEADERS: dict = {
        "Content-Type": "application/json",
        "Accept": "application/json",
    }

    # 认证Token（从环境变量读取，可动态更新）
    _token: str = os.getenv("AUTH_TOKEN", "")

    @property
    def auth_headers(self) -> dict:
        """带认证的请求头"""
        headers = self.HEADERS.copy()
        if self._token:
            headers["Authorization"] = f"Bearer {self._token}"
        return headers

    def set_token(self, token: str) -> None:
        """动态设置token（从登录接口获取后调用）"""
        self._token = token


# 全局单例
settings = Settings()
