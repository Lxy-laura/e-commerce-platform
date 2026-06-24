import pytest
from utils.http_client import HttpClient

@pytest.fixture(scope="session")
def http_client():
    """创建HTTP客户端实例"""
    client = HttpClient()
    return client

@pytest.fixture(scope="session")
def admin_token(http_client):
    """管理员登录token"""
    login_data = {
        "username": "admin",
        "password": "123",
        "role": "ADMIN"
    }
    response = http_client.post("/user/login", json=login_data)
    if response["code"] == 200:
        http_client.set_token(response["data"]["token"])
        return response["data"]["token"]
    else:
        pytest.skip("登录失败，跳过需要认证的测试")

@pytest.fixture(scope="function")
def clean_test_data():
    """测试前后清理测试数据"""
    # 测试前准备
    yield
    # 测试后清理（可以在这里添加清理逻辑）
    pass
