#!/bin/bash

# Python接口测试运行脚本

echo "========================================"
echo "  Python接口自动化测试"
echo "========================================"

# 创建报告目录
mkdir -p reports

# 检查Python环境
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python3 未安装"
    exit 1
fi

# 检查依赖
echo "[INFO] 检查依赖..."
pip list | grep -q "requests" || pip install requests
pip list | grep -q "pytest" || pip install pytest
pip list | grep -q "pytest-html" || pip install pytest-html

echo "[INFO] 依赖检查完成"

# 运行测试
echo "[INFO] 开始运行测试..."
cd /workspace/python-api-test

# 运行用户模块测试
echo "[INFO] 运行用户模块测试..."
python -m pytest testcases/test_user_api.py -v --html=reports/user_api_report.html

# 运行商品模块测试
echo "[INFO] 运行商品模块测试..."
python -m pytest testcases/test_goods_api.py -v --html=reports/goods_api_report.html

# 运行全部测试
echo "[INFO] 运行全部测试..."
python -m pytest testcases/ -v --html=reports/full_report.html

echo ""
echo "[SUCCESS] 测试完成！报告已生成在 reports/ 目录"
echo "========================================"
