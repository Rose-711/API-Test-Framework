"""
还款核销模块测试
=================
场景覆盖：
  - P0: 全额还款
  - P1: 更新借款单（全量更新）
  - P1: 删除借款单
  - P2: 测试数据完整性
"""
import allure
import pytest

from schemas.loan_schemas import LOAN_REQUIRED_FIELDS
from utils.assertations import assert_status_code, assert_json_schema


@allure.feature("还款核销")
@allure.story("借款单更新")
class TestLoanUpdate:
    """借款单更新场景"""

    @allure.title("【P1】全量更新借款单 — PUT 幂等性验证")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    @pytest.mark.p1
    def test_update_loan_full(self, loan_api):
        """PUT /posts/{id} — 全量更新，验证幂等性"""
        post_id = 1
        payload = {
            "id": post_id,
            "title": "已更新-还款完成",
            "body": "该借款已全额还款，状态已更新",
            "userId": 1,
        }

        with allure.step(f"更新借款单 ID={post_id}"):
            resp = loan_api.update_post(post_id, payload)

        with allure.step("验证状态码 200"):
            assert_status_code(resp.status_code, 200, f"PUT /posts/{post_id}")

        data = resp.json()
        with allure.step("验证更新后的数据"):
            assert data["title"] == payload["title"], "标题未更新"
            assert data["body"] == payload["body"], "内容未更新"

        with allure.step("【幂等性验证】再次执行相同PUT请求"):
            resp2 = loan_api.update_post(post_id, payload)
            assert_status_code(resp2.status_code, 200, "幂等验证")
            assert resp2.json()["title"] == payload["title"], "幂等性失败: 多次PUT结果不一致"

        allure.attach(str(data), name="更新结果", attachment_type=allure.attachment_type.TEXT)


@allure.feature("还款核销")
@allure.story("借款单删除")
class TestLoanDelete:
    """借款单删除场景"""

    @allure.title("【P1】删除借款单 — 状态码验证")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    @pytest.mark.p1
    def test_delete_loan(self, loan_api):
        """DELETE /posts/{id} — 验证删除成功返回 200 或 204"""
        with allure.step("删除借款单 ID=1"):
            resp = loan_api.delete_post(1)

        with allure.step("验证状态码为 200 或 204"):
            assert resp.status_code in (200, 204), \
                f"删除应返回 200/204，实际: {resp.status_code}"
            allure.attach(str(resp.status_code), name="删除状态码", attachment_type=allure.attachment_type.TEXT)


@allure.feature("还款核销")
@allure.story("数据完整性")
class TestLoanDataIntegrity:
    """数据完整性校验场景"""

    @allure.title("【P2】验证借款单数据结构 — 所有必填字段存在")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.p2
    def test_loan_data_structure(self, loan_api):
        """验证返回的借款单数据包含所有必填字段"""
        with allure.step("获取第一条借款单"):
            resp = loan_api.get_post(1)

        data = resp.json()
        with allure.step("校验必填字段"):
            assert_json_schema(data, LOAN_REQUIRED_FIELDS)

        with allure.step("字段类型校验"):
            assert isinstance(data["id"], int), "id 应为整型"
            assert isinstance(data["userId"], int), "userId 应为整型"
            assert isinstance(data["title"], str), "title 应为字符串"
            assert isinstance(data["body"], str), "body 应为字符串"
            assert len(data["title"]) > 0, "title 不应为空"
            assert data["id"] > 0, "id 应大于0"

        allure.attach(
            str(data), name="完整数据结构",
            attachment_type=allure.attachment_type.TEXT,
        )
