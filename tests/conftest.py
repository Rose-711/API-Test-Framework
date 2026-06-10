"""
测试级 Fixtures — 供 tests/ 目录下所有用例使用
"""
import allure
import pytest

from api.loan_api import LoanAPI


@pytest.fixture(scope="class")
def loan_api() -> LoanAPI:
    """提供LoanAPI实例（类级别，每个类共享一个）"""
    return LoanAPI()


@pytest.fixture
def new_post_id(loan_api: LoanAPI) -> int:
    """
    创建一条借款单用于后续测试
    用例依赖：先创建，再查询/更新/删除
    """
    with allure.step("【前置条件】创建测试借款单"):
        resp = loan_api.create_post(
            title="测试-自动化借款单",
            body="该数据由自动化测试创建，用于后续操作",
            user_id=1,
        )
        post_id = resp.json().get("id")
        assert post_id is not None, "创建借款单失败"
        print(f"创建测试借款单, ID: {post_id}")
    yield post_id
    print(f"测试完成, 借款单 ID: {post_id}")
