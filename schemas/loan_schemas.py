"""借款模块接口响应模型 — 使用pydantic校验字段类型和值"""
from pydantic import BaseModel, Field


class LoanApplyResponse(BaseModel):
    """借款申请响应模型"""
    userId: int = Field(..., description="用户ID")
    id: int = Field(..., description="借款单ID")
    title: str = Field(..., description="标题")
    body: str = Field(..., description="内容")


class LoanListResponse(BaseModel):
    """借款列表响应模型 — 单条"""
    userId: int
    id: int
    title: str
    body: str


class LoanErrorResponse(BaseModel):
    """错误响应模型"""
    code: str = Field(default="", description="业务错误码")
    message: str = Field(default="", description="错误信息")


# 必填字段列表（用于快速校验）
LOAN_REQUIRED_FIELDS = ["userId", "id", "title", "body"]
LOAN_LIST_REQUIRED_FIELDS = ["userId", "id", "title", "body"]
