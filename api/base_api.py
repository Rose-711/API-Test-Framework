"""基础API封装 — 统一的请求发送、日志、超时处理"""
import allure
import requests
from requests.exceptions import RequestException

from config import settings
from utils.log import logger


class BaseAPI:
    """所有API模块的基类，封装了通用的请求方法"""

    def __init__(self):
        self.base_url = settings.BASE_URL.rstrip("/")
        self.timeout = settings.REQUEST_TIMEOUT
        self.session = requests.Session()
        self.session.headers.update(settings.HEADERS)

    def _log_request(self, method: str, url: str, **kwargs) -> None:
        """记录请求详情"""
        logger.info(f"[→] {method.upper()} {url}")
        if kwargs.get("params"):
            logger.info(f"    Params: {kwargs['params']}")
        if kwargs.get("json"):
            logger.info(f"    Body: {kwargs['json']}")

    def _log_response(self, resp: requests.Response) -> None:
        """记录响应详情"""
        logger.info(f"[←] {resp.status_code} ({resp.elapsed.total_seconds():.2f}s)")
        try:
            body = resp.json()
            logger.info(f"    Body: {body}")
        except ValueError:
            logger.info(f"    Body: {resp.text[:200]}")

    def _request(self, method: str, endpoint: str, **kwargs) -> requests.Response:
        """统一的请求入口"""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        self._log_request(method, url, **kwargs)
        try:
            resp = self.session.request(method, url, timeout=self.timeout, **kwargs)
            self._log_response(resp)
            return resp
        except RequestException as e:
            logger.error(f"请求失败: {e}")
            raise

    @allure.step("GET {endpoint}")
    def get(self, endpoint: str, params: dict = None, **kwargs) -> requests.Response:
        """GET请求"""
        return self._request("GET", endpoint, params=params, **kwargs)

    @allure.step("POST {endpoint}")
    def post(self, endpoint: str, json: dict = None, **kwargs) -> requests.Response:
        """POST请求"""
        return self._request("POST", endpoint, json=json, **kwargs)

    @allure.step("PUT {endpoint}")
    def put(self, endpoint: str, json: dict = None, **kwargs) -> requests.Response:
        """PUT请求"""
        return self._request("PUT", endpoint, json=json, **kwargs)

    @allure.step("DELETE {endpoint}")
    def delete(self, endpoint: str, **kwargs) -> requests.Response:
        """DELETE请求"""
        return self._request("DELETE", endpoint, **kwargs)

    @allure.step("设置Token")
    def set_auth_token(self, token: str) -> None:
        """设置鉴权Token"""
        settings.set_token(token)
        self.session.headers.update(settings.auth_headers)
        logger.info(f"Token已设置: {token[:20]}...")
