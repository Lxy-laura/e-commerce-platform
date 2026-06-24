import pytest
from utils.http_client import HttpClient

client = HttpClient()

@pytest.fixture(scope="module")
def auth_token():
    """登录获取token"""
    login_data = {
        "username": "admin",
        "password": "123",
        "role": "ADMIN"
    }
    response = client.post("/user/login", json=login_data)
    client.set_token(response["data"]["token"])
    return response["data"]["token"]

class TestGoodsAPI:
    """商品模块接口测试类"""
    
    def test_get_goods_list(self):
        """测试获取商品列表（无需登录）"""
        response = client.get("/goods/selectAll")
        
        assert response["status_code"] == 200
        assert response["code"] == 200
        assert isinstance(response["data"], list)
    
    def test_get_goods_by_id(self):
        """测试根据ID获取商品"""
        list_response = client.get("/goods/selectAll")
        if list_response["data"]:
            goods_id = list_response["data"][0]["id"]
            response = client.get("/goods/selectById", params={"id": goods_id})
            
            assert response["status_code"] == 200
            assert response["code"] == 200
            assert response["data"]["id"] == goods_id
    
    def test_pagination_goods(self):
        """测试分页查询商品"""
        params = {
            "pageNum": 1,
            "pageSize": 10,
            "name": ""
        }
        response = client.get("/goods/selectPage", params=params)
        
        assert response["status_code"] == 200
        assert response["code"] == 200
        assert "records" in response["data"]
        assert "total" in response["data"]
    
    def test_get_hot_sales(self):
        """测试获取热销商品"""
        response = client.get("/goods/sales")
        
        assert response["status_code"] == 200
        assert response["code"] == 200
        assert isinstance(response["data"], list)
    
    def test_get_new_arrivals(self):
        """测试获取新品上架"""
        response = client.get("/goods/times")
        
        assert response["status_code"] == 200
        assert response["code"] == 200
        assert isinstance(response["data"], list)
    
    def test_create_goods(self, auth_token):
        """测试创建商品"""
        new_goods = {
            "name": "测试商品",
            "price": 99.99,
            "stock": 100,
            "typeId": 1,
            "description": "测试描述",
            "image": "test.jpg",
            "sales": 0
        }
        response = client.post("/goods/add", json=new_goods)
        
        assert response["status_code"] == 200
        assert response["code"] == 200
    
    def test_update_goods(self, auth_token):
        """测试更新商品"""
        response = client.post("/goods/add", json={
            "name": "更新测试商品",
            "price": 88.88,
            "stock": 50,
            "typeId": 1,
            "description": "更新前描述",
            "image": "test.jpg",
            "sales": 0
        })
        
        list_response = client.get("/goods/selectAll")
        goods_to_update = next(
            (g for g in list_response["data"] if g["name"] == "更新测试商品"),
            None
        )
        
        if goods_to_update:
            update_data = {
                "id": goods_to_update["id"],
                "name": "更新测试商品",
                "price": 77.77,
                "stock": 80,
                "typeId": 1,
                "description": "更新后描述",
                "image": "test.jpg",
                "sales": 0
            }
            response = client.put("/goods/update", json=update_data)
            
            assert response["status_code"] == 200
            assert response["code"] == 200
    
    def test_delete_goods(self, auth_token):
        """测试删除商品"""
        client.post("/goods/add", json={
            "name": "删除测试商品",
            "price": 66.66,
            "stock": 30,
            "typeId": 1,
            "description": "删除测试",
            "image": "test.jpg",
            "sales": 0
        })
        
        list_response = client.get("/goods/selectAll")
        goods_to_delete = next(
            (g for g in list_response["data"] if g["name"] == "删除测试商品"),
            None
        )
        
        if goods_to_delete:
            response = client.delete("/goods/delete", params={"id": goods_to_delete["id"]})
            
            assert response["status_code"] == 200
            assert response["code"] == 200

if __name__ == "__main__":
    pytest.main([__file__, "-v", "--html=goods_report.html"])
