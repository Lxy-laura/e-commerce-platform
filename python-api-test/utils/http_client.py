import requests
import json
from config.settings import ENV_CONFIG, DEFAULT_ENV, DEFAULT_HEADERS

class HttpClient:
    def __init__(self, env=DEFAULT_ENV):
        self.base_url = ENV_CONFIG[env]["base_url"]
        self.timeout = ENV_CONFIG[env]["timeout"]
        self.headers = DEFAULT_HEADERS.copy()
        self.session = requests.Session()
    
    def set_header(self, key, value):
        """设置请求头"""
        self.headers[key] = value
    
    def set_token(self, token):
        """设置认证token"""
        self.headers["token"] = token
    
    def get(self, url, params=None, **kwargs):
        """发送GET请求"""
        full_url = f"{self.base_url}{url}"
        try:
            response = self.session.get(
                full_url,
                params=params,
                headers=self.headers,
                timeout=self.timeout,
                **kwargs
            )
            return self._parse_response(response)
        except Exception as e:
            return {"code": -1, "msg": str(e), "data": None}
    
    def post(self, url, data=None, json=None, **kwargs):
        """发送POST请求"""
        full_url = f"{self.base_url}{url}"
        try:
            response = self.session.post(
                full_url,
                data=data,
                json=json,
                headers=self.headers,
                timeout=self.timeout,
                **kwargs
            )
            return self._parse_response(response)
        except Exception as e:
            return {"code": -1, "msg": str(e), "data": None}
    
    def put(self, url, data=None, json=None, **kwargs):
        """发送PUT请求"""
        full_url = f"{self.base_url}{url}"
        try:
            response = self.session.put(
                full_url,
                data=data,
                json=json,
                headers=self.headers,
                timeout=self.timeout,
                **kwargs
            )
            return self._parse_response(response)
        except Exception as e:
            return {"code": -1, "msg": str(e), "data": None}
    
    def delete(self, url, params=None, **kwargs):
        """发送DELETE请求"""
        full_url = f"{self.base_url}{url}"
        try:
            response = self.session.delete(
                full_url,
                params=params,
                headers=self.headers,
                timeout=self.timeout,
                **kwargs
            )
            return self._parse_response(response)
        except Exception as e:
            return {"code": -1, "msg": str(e), "data": None}
    
    def _parse_response(self, response):
        """解析响应"""
        try:
            result = response.json()
        except json.JSONDecodeError:
            result = {
                "code": response.status_code,
                "msg": "响应不是JSON格式",
                "data": response.text
            }
        return {
            "status_code": response.status_code,
            "code": result.get("code", response.status_code),
            "msg": result.get("msg", "success"),
            "data": result.get("data"),
            "headers": dict(response.headers)
        }
