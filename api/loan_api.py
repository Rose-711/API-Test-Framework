"""借款模块API封装 — 业务接口 + Allure步骤描述"""
import allure
from api.base_api import BaseAPI


class LoanAPI(BaseAPI):
    """借款相关接口"""

    def __init__(self):
        super().__init__()

    @allure.step("获取借款单列表")
    def list_posts(self, params: dict = None) -> dict:
        """GET /posts — 获取所有借款单"""
        resp = self.get("/posts", params=params)
        return resp

    @allure.step("获取借款单详情 — ID: {post_id}")
    def get_post(self, post_id: int) -> dict:
        """GET /posts/{id} — 获取单笔借款单"""
        resp = self.get(f"/posts/{post_id}")
        return resp

    @allure.step("创建借款申请 — title: {title}")
    def create_post(self, title: str, body: str, user_id: int) -> dict:
        """POST /posts — 提交借款申请"""
        payload = {
            "title": title,
            "body": body,
            "userId": user_id,
        }
        with allure.step(f"请求体: title={title}, body={body}, userId={user_id}"):
            resp = self.post("/posts", json=payload)
        return resp

    @allure.step("更新借款单 — ID: {post_id}")
    def update_post(self, post_id: int, payload: dict) -> dict:
        """PUT /posts/{id} — 全量更新借款单"""
        resp = self.put(f"/posts/{post_id}", json=payload)
        return resp

    @allure.step("删除借款单 — ID: {post_id}")
    def delete_post(self, post_id: int) -> dict:
        """DELETE /posts/{id} — 删除借款单"""
        resp = self.delete(f"/posts/{post_id}")
        return resp


# 全局单例
loan_api = LoanAPI()
