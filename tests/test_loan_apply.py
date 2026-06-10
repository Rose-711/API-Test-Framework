"""
借款申请模块测试
=================
场景覆盖：
  - P0: 正常提交借款申请
  - P1: 获取单笔借款单详情
  - P1: 借款单不存在（异常场景）
  - P2: 边界值参数（负数、0、不存在ID）
"""
import allure
import pytest

from data.test_data import LOAN_APPLY_VALID, LOAN_REPAY_INVALID
from schemas.loan_schemas import LOAN_REQUIRED_FIELDS
from utils.assertations import assert_status_code, assert_json_schema


@allure.feature("借款申请")
@allure.story("借款单查询")
class TestLoanQuery:
    """借款单查询场景"""

    @allure.title("【P0】获取所有借款单列表 — 返回正常")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    @pytest.mark.p0
    def test_list_all_loans(self, loan_api):
        """GET /posts — 验证列表返回正确"""
        with allure.step("发送请求"):
            resp = loan_api.list_posts()

        with allure.step("验证状态码 200"):
            assert_status_code(resp.status_code, 200, "GET /posts")

        data = resp.json()
        with allure.step("验证返回数据为数组"):
            assert isinstance(data, list), "响应体应为数组"
            assert len(data) > 0, "数组不应为空"

        with allure.step(f"验证数据结构共 {len(data)} 条"):
            assert_json_schema(data[0], LOAN_REQUIRED_FIELDS)

    @allure.title("【P1】获取单笔借款单详情")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    @pytest.mark.p1
    @pytest.mark.parametrize("post_id, expected_title_prefix", [
        (1, "sunt"),
        (2, "qui"),
        (3, "ea"),
    ], ids=["ID=1", "ID=2", "ID=3"])
    def test_get_loan_by_id(self, loan_api, post_id, expected_title_prefix):
        """GET /posts/{id} — 参数化验证多个ID"""
        with allure.step(f"查询借款单 ID={post_id}"):
            resp = loan_api.get_post(post_id)

        with allure.step("验证状态码 200"):
            assert_status_code(resp.status_code, 200, f"GET /posts/{post_id}")

        data = resp.json()
        with allure.step("验证返回的数据一致性"):
            assert data["id"] == post_id, f"ID不匹配: 期望 {post_id}, 实际 {data['id']}"
            assert data["title"].startswith(expected_title_prefix), \
                f"标题前缀不匹配: '{data['title']}' 应以 '{expected_title_prefix}' 开头"

    @allure.title("【P1】查询不存在的借款单 — 返回404")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    @pytest.mark.p1
    @pytest.mark.parametrize("post_id, expected_status, desc", [
        (0, 404, "ID=0"),
        (-1, 404, "ID为负数"),
        (99999, 404, "不存在的ID"),
    ])
    def test_get_nonexistent_loan(self, loan_api, post_id, expected_status, desc):
        """GET /posts/{id} — 异常场景：边界值"""
        with allure.step(f"查询借款单 ID={post_id}（{desc}）"):
            resp = loan_api.get_post(post_id)

        with allure.step(f"验证状态码 {expected_status}"):
            assert_status_code(resp.status_code, expected_status, f"GET /posts/{post_id}（{desc}）")


@allure.feature("借款申请")
@allure.story("创建借款单")
class TestLoanCreate:
    """借款单创建场景"""

    @allure.title("【P0】提交有效的借款申请 — 创建成功")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    @pytest.mark.p0
    @pytest.mark.parametrize("data", LOAN_APPLY_VALID, ids=["出差预支", "设备采购"])
    def test_create_loan_success(self, loan_api, data):
        """POST /posts — 正常创建借款申请"""
        with allure.step(f"提交借款申请: {data['title']}"):
            resp = loan_api.create_post(
                title=data["title"],
                body=data["body"],
                user_id=data["userId"],
            )

        with allure.step("验证状态码 201 Created"):
            assert_status_code(resp.status_code, 201, "POST /posts")

        body = resp.json()
        with allure.step("验证返回数据"):
            assert body["title"] == data["title"], "标题不一致"
            assert body["body"] == data["body"], "内容不一致"
            assert body["userId"] == data["userId"], "用户ID不一致"
            assert "id" in body, "返回缺少借款单ID"

        with allure.step(f"创建成功, 借款单ID: {body['id']}"):
            allure.attach(
                str(body),
                name="创建结果",
                attachment_type=allure.attachment_type.TEXT,
            )

    @allure.title("【P2】测试借款单接口响应时间")
    @allure.severity(allure.severity_level.TRIVIAL)
    @pytest.mark.slow
    @pytest.mark.p2
    def test_response_time(self, loan_api):
        """验证接口响应时间在合理范围内"""
        with allure.step("测量响应时间"):
            resp = loan_api.list_posts()

        elapsed = resp.elapsed.total_seconds()
        threshold = 3.0
        with allure.step(f"响应时间: {elapsed:.2f}s，阈值: {threshold}s"):
            assert elapsed < threshold, f"响应超时: {elapsed:.2f}s ≥ {threshold}s"
