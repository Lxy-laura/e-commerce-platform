import pytest
from utils.http_client import HttpClient

# 创建HTTP客户端实例
client = HttpClient()

@pytest.fixture(scope="module")
def auth_token():
    """登录获取token的fixture"""
    login_data = {
        "username": "admin",
        "password": "123",
        "role": "ADMIN"
    }
    response = client.post("/user/login", json=login_data)
    assert response["code"] == 200, f"登录失败: {response['msg']}"
    token = response["data"]["token"]
    client.set_token(token)
    return token

class TestUserAPI:
    """用户模块接口测试类"""
    
    def test_login_success(self):
        """测试用户登录成功"""
        login_data = {
            "username": "admin",
            "password": "123",
            "role": "ADMIN"
        }
        response = client.post("/user/login", json=login_data)
        
        # 断言响应状态码
        assert response["status_code"] == 200
        # 断言业务状态码
        assert response["code"] == 200
        # 断言返回数据
        assert "token" in response["data"]
        assert response["data"]["username"] == "admin"
        
        # 设置token供后续接口使用
        client.set_token(response["data"]["token"])
    
    def test_login_fail_wrong_password(self):
        """测试登录失败（密码错误）"""
        login_data = {
            "username": "admin",
            "password": "wrong_password",
            "role": "ADMIN"
        }
        response = client.post("/user/login", json=login_data)
        
        assert response["code"] != 200
    
    def test_login_fail_empty_username(self):
        """测试登录失败（用户名为空）"""
        login_data = {
            "username": "",
            "password": "123",
            "role": "ADMIN"
        }
        response = client.post("/user/login", json=login_data)
        
        assert response["code"] != 200
    
    def test_get_user_list(self, auth_token):
        """测试获取用户列表"""
        response = client.get("/user/selectAll")
        
        assert response["status_code"] == 200
        assert response["code"] == 200
        assert isinstance(response["data"], list)
    
    def test_get_user_by_id(self, auth_token):
        """测试根据ID获取用户"""
        # 先获取用户列表，取第一个用户的ID
        list_response = client.get("/user/selectAll")
        if list_response["data"]:
            user_id = list_response["data"][0]["id"]
            response = client.get(f"/user/selectById/{user_id}")
            
            assert response["status_code"] == 200
            assert response["code"] == 200
            assert response["data"]["id"] == user_id
    
    def test_create_user(self, auth_token):
        """测试创建用户"""
        new_user = {
            "username": "test_user_001",
            "password": "123456",
            "name": "测试用户",
            "role": "USER"
        }
        response = client.post("/user/add", json=new_user)
        
        assert response["status_code"] == 200
        assert response["code"] == 200
    
    def test_update_user(self, auth_token):
        """测试更新用户"""
        # 先创建一个用户
        create_response = client.post("/user/add", json={
            "username": "test_update",
            "password": "123",
            "name": "更新测试",
            "role": "USER"
        })
        
        # 获取用户ID并更新
        list_response = client.get("/user/selectAll")
        user_to_update = next(
            (u for u in list_response["data"] if u["username"] == "test_update"),
            None
        )
        
        if user_to_update:
            update_data = {
                "id": user_to_update["id"],
                "username": "test_update",
                "name": "更新后名称",
                "role": "USER"
            }
            response = client.put("/user/update", json=update_data)
            
            assert response["status_code"] == 200
            assert response["code"] == 200
    
    def test_delete_user(self, auth_token):
        """测试删除用户"""
        # 先创建一个用户
        client.post("/user/add", json={
            "username": "test_delete",
            "password": "123",
            "name": "删除测试",
            "role": "USER"
        })
        
        # 获取用户ID并删除
        list_response = client.get("/user/selectAll")
        user_to_delete = next(
            (u for u in list_response["data"] if u["username"] == "test_delete"),
            None
        )
        
        if user_to_delete:
            response = client.delete(f"/user/delete/{user_to_delete['id']}")
            
            assert response["status_code"] == 200
            assert response["code"] == 200
    
    def test_pagination_users(self, auth_token):
        """测试分页查询用户"""
        params = {
            "pageNum": 1,
            "pageSize": 10,
            "username": ""
        }
        response = client.get("/user/selectByPage", params=params)
        
        assert response["status_code"] == 200
        assert response["code"] == 200
        assert "records" in response["data"]
        assert "total" in response["data"]

if __name__ == "__main__":
    pytest.main([__file__, "-v", "--html=report.html"])
