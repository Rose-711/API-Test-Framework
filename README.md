# 🚀 API 接口自动化测试框架

> Python + Requests + Pytest + Allure

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![Pytest](https://img.shields.io/badge/Pytest-8.0%2B-green)](https://docs.pytest.org/)
[![Allure](https://img.shields.io/badge/Allure-Report-orange)](https://docs.qameta.io/allure-report/)

## 📖 框架定位

面向测试工程师的接口自动化测试框架，**开箱即用**，适合企业级API项目。

### 核心特性

- ✅ **分层设计** — API层 / 用例层 / 数据层 分离
- ✅ **数据驱动** — 参数化测试，覆盖多组数据
- ✅ **响应模型校验** — 全字段类型和值验证
- ✅ **Allure报告** — 可视化测试报告，含步骤和日志
- ✅ **环境隔离** — 多环境配置（dev/test/pre/prod）
- ✅ **日志记录** — 每个请求自动记录请求/响应详情
- ✅ **CI/CD就绪** — GitHub Actions 一键执行

## 🚀 快速开始

### 环境要求

- Python 3.10+
- Allure CLI（可选，生成报告用）

### 安装

```bash
# 克隆项目
git clone https://github.com/Rose-711/api-test-framework.git
cd api-test-framework

# 安装依赖
pip install -r requirements.txt
```

### 运行测试

```bash
# 运行所有测试
pytest

# 运行冒烟测试
pytest -m smoke

# 运行指定模块
pytest tests/test_loan_apply.py

# 生成Allure报告
pytest --alluredir=reports/allure-results
allure serve reports/allure-results
```

## 📁 项目结构

```
api-test-framework/
├── config/              # 配置管理
│   └── settings.py      # 环境变量/URL/超时配置
├── api/                 # API层
│   ├── base_api.py      # 基础请求封装（GET/POST/PUT/DELETE）
│   └── loan_api.py      # 借款模块API
├── data/                # 测试数据
│   └── test_data.py     # 参数化数据
├── schemas/             # 响应模型
│   └── loan_schemas.py  # 响应字段校验
├── utils/               # 工具
│   ├── logger.py        # 日志
│   └── assertions.py    # 自定义断言
├── tests/               # 测试用例
│   ├── conftest.py      # Fixtures
│   ├── test_loan_apply.py
│   └── test_loan_repay.py
├── conftest.py          # 全局Fixtures
├── pytest.ini           # Pytest配置
├── pyproject.toml       # 项目元数据
└── requirements.txt     # 依赖
```

## 🧪 测试场景覆盖

| 模块 | 测试点 | 级别 |
|------|--------|:----:|
| 借款申请 | 正常提交、预算不足、金额超额、负数金额 | P0/P1 |
| 还款核销 | 全额还款、部分还款、费用冲销 | P0/P1 |
| 逾期管理 | 逾期查询、逾期天数计算、罚金计算 | P1/P2 |
| 接口通用 | Token鉴权、参数边界、响应时间 | P0/P1 |

## 🎯 面试价值

这个框架展示了你的测试工程能力：

- **分层设计思维** — 代码复用，维护成本低
- **接口测试方法论** — 正常+异常+边界全覆盖
- **数据驱动** — 一套脚本多组数据
- **报告能力** — Allure报告可视化，适合团队协作
- **CI/CD意识** — 集成GitHub Actions自动执行

## 📄 License

MIT
