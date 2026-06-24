# Python 接口自动化测试框架

## 项目结构

```
python-api-test/
├── config/                    # 配置文件
│   └── settings.py            # 环境配置
├── utils/                     # 工具类
│   └── http_client.py         # HTTP请求封装
├── testcases/                 # 测试用例
│   ├── conftest.py            # 共享fixtures
│   ├── test_user_api.py       # 用户模块测试
│   └── test_goods_api.py      # 商品模块测试
├── reports/                   # 测试报告（自动生成）
├── run_tests.sh               # 测试运行脚本
└── README.md                  # 使用说明
```

## 快速开始

### 1. 安装依赖

```bash
pip install requests pytest pytest-html
```

### 2. 配置环境

编辑 `config/settings.py`，修改测试环境配置：

```python
ENV_CONFIG = {
    "dev": {
        "base_url": "http://localhost:8080",  # 修改为你的API地址
        "timeout": 30
    }
}
```

### 3. 运行测试

#### 运行全部测试

```bash
cd /workspace/python-api-test
python -m pytest testcases/ -v --html=reports/full_report.html
```

#### 运行单个模块

```bash
# 运行用户模块
python -m pytest testcases/test_user_api.py -v --html=reports/user_report.html

# 运行商品模块
python -m pytest testcases/test_goods_api.py -v --html=reports/goods_report.html
```

#### 使用脚本运行

```bash
chmod +x run_tests.sh
./run_tests.sh
```

## 测试用例编写规范

### 1. 导入模块

```python
import pytest
from utils.http_client import HttpClient
```

### 2. 创建测试类

```python
class TestUserAPI:
    """用户模块接口测试类"""
    
    def test_login_success(self):
        """测试用户登录成功"""
        # 1. 准备测试数据
        login_data = {"username": "admin", "password": "123", "role": "ADMIN"}
        
        # 2. 发送请求
        response = client.post("/user/login", json=login_data)
        
        # 3. 断言验证
        assert response["status_code"] == 200
        assert response["code"] == 200
        assert "token" in response["data"]
```

### 3. 使用 Fixtures

```python
@pytest.fixture(scope="module")
def auth_token():
    """登录获取token"""
    login_data = {"username": "admin", "password": "123", "role": "ADMIN"}
    response = client.post("/user/login", json=login_data)
    client.set_token(response["data"]["token"])
    return response["data"]["token"]

def test_get_user_list(self, auth_token):
    """测试获取用户列表（需要登录）"""
    response = client.get("/user/selectAll")
    assert response["code"] == 200
```

## HTTP 客户端使用说明

### 基本用法

```python
from utils.http_client import HttpClient

# 创建客户端
client = HttpClient(env="dev")

# GET请求
response = client.get("/goods/selectAll")

# POST请求
response = client.post("/user/login", json={"username": "admin", "password": "123"})

# PUT请求
response = client.put("/user/update", json={"id": 1, "name": "新名称"})

# DELETE请求
response = client.delete("/user/delete/1")
```

### 响应结构

```python
{
    "status_code": 200,    # HTTP状态码
    "code": 200,           # 业务状态码
    "msg": "success",      # 提示信息
    "data": {...},         # 响应数据
    "headers": {...}       # 响应头
}
```

## 常用 pytest 参数

| 参数 | 说明 | 示例 |
|------|------|------|
| `-v` | 详细输出 | `pytest -v` |
| `-x` | 失败立即停止 | `pytest -x` |
| `-k` | 按关键字筛选 | `pytest -k "login"` |
| `--html` | 生成HTML报告 | `pytest --html=report.html` |
| `-m` | 按标记筛选 | `pytest -m "smoke"` |

## 最佳实践

1. **测试用例独立性**：每个测试用例应独立，不依赖其他用例的执行顺序
2. **使用fixtures**：将重复的操作（如登录）提取为fixtures
3. **参数化测试**：使用`@pytest.mark.parametrize`实现数据驱动测试
4. **断言清晰**：断言应明确，包含预期值和实际值
5. **清理测试数据**：在fixture的yield后添加清理逻辑

## 示例：参数化测试

```python
import pytest

@pytest.mark.parametrize("username,password,expected", [
    ("admin", "123", 200),
    ("admin", "wrong", 401),
    ("", "123", 400),
    ("nonexistent", "123", 401),
])
def test_login_parametrized(username, password, expected):
    """参数化测试登录接口"""
    response = client.post("/user/login", json={
        "username": username,
        "password": password,
        "role": "ADMIN"
    })
    assert response["code"] == expected
```
