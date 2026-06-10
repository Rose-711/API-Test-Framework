"""自定义断言 — 增强断言可读性和错误信息"""
import json


def assert_status_code(actual: int, expected: int, endpoint: str = "") -> None:
    """断言HTTP状态码"""
    assert actual == expected, (
        f"[{endpoint}] 状态码错误: 期望 {expected}, 实际 {actual}"
    )


def assert_json_key(response_body: dict, key: str, expected: object = None) -> None:
    """断言JSON中某个key的值"""
    assert key in response_body, f"响应体中缺少字段: {key}"
    if expected is not None:
        actual = response_body[key]
        assert actual == expected, (
            f"字段 '{key}' 值错误: 期望 {expected}, 实际 {actual}"
        )


def assert_json_schema(response_body: dict, required_fields: list) -> None:
    """断言响应体包含所有必填字段"""
    missing = [f for f in required_fields if f not in response_body]
    assert not missing, f"响应体缺少必填字段: {missing}"


def assert_response_time(response_time: float, max_time: float = 3.0) -> None:
    """断言响应时间不超过阈值（秒）"""
    assert response_time < max_time, (
        f"响应超时: {response_time:.2f}s > {max_time}s"
    )


def pretty_print(response_body: dict) -> str:
    """格式化打印JSON"""
    return json.dumps(response_body, indent=2, ensure_ascii=False)
