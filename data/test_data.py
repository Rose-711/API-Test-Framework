"""测试数据 — 按场景分类，支持参数化"""

# ======== 借款申请测试数据 ========

# 正常场景：有效的借款申请
LOAN_APPLY_VALID = [
    {
        "title": "北京出差-机票酒店预支",
        "body": "因公出差北京，申请预支差旅费用",
        "userId": 1,
    },
    {
        "title": "项目采购-设备费",
        "body": "采购开发团队所需设备",
        "userId": 2,
    },
]

# 异常场景：边界值/非法输入
LOAN_APPLY_INVALID = [
    {
        "title": "",
        "body": "空标题",
        "userId": 1,
        "desc": "标题为空",
    },
    {
        "title": "超额借款",
        "body": "金额超出单笔限额",
        "userId": -1,
        "desc": "用户ID为负数",
    },
]

# ======== 还款核销测试数据 ========

LOAN_REPAY_VALID = [
    {"post_id": 1, "title_prefix": "sunt"},
    {"post_id": 2, "title_prefix": "qui"},
    {"post_id": 3, "title_prefix": "ea"},
]

LOAN_REPAY_INVALID = [
    {"post_id": 0, "expected_status": 404, "desc": "ID为0"},
    {"post_id": -1, "expected_status": 404, "desc": "ID为负数"},
    {"post_id": 99999, "expected_status": 404, "desc": "不存在的ID"},
]
