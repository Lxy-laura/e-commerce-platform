# 接口测试配置文件

# 测试环境配置
ENV_CONFIG = {
    "dev": {
        "base_url": "http://localhost:8080",
        "timeout": 30
    },
    "test": {
        "base_url": "http://test.example.com",
        "timeout": 30
    },
    "prod": {
        "base_url": "http://api.example.com",
        "timeout": 30
    }
}

# 默认环境
DEFAULT_ENV = "dev"

# 请求头配置
DEFAULT_HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json"
}
