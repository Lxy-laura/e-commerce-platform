#!/bin/bash

# 电商平台接口自动化测试脚本
# 使用 Newman 运行 Postman Collection，生成 HTML 报告

echo "========================================"
echo "  电商平台接口自动化测试开始"
echo "========================================"

# 定义路径变量
COLLECTION_FILE="/workspace/postman/e-commerce-api.json"
REPORTS_DIR="/workspace/postman/reports"
TIMESTAMP=$(date +"%Y%m%d-%H%M%S")
REPORT_FILE="$REPORTS_DIR/api-test-report-$TIMESTAMP.html"

# 创建报告目录
mkdir -p "$REPORTS_DIR"

# 检查 Newman 是否安装
if ! command -v newman &> /dev/null; then
    echo "[INFO] Newman 未安装，正在安装..."
    npm install -g newman newman-reporter-html
    if [ $? -ne 0 ]; then
        echo "[ERROR] Newman 安装失败"
        exit 1
    fi
    echo "[INFO] Newman 安装成功"
fi

# 检查 HTML 报告插件
if ! newman -h | grep -q "reporter-html"; then
    echo "[INFO] HTML 报告插件未安装，正在安装..."
    npm install -g newman-reporter-html
    if [ $? -ne 0 ]; then
        echo "[ERROR] HTML 报告插件安装失败"
        exit 1
    fi
    echo "[INFO] HTML 报告插件安装成功"
fi

echo "[INFO] 开始运行接口测试..."
echo "[INFO] Collection: $COLLECTION_FILE"
echo "[INFO] 报告输出: $REPORT_FILE"
echo ""

# 运行 Newman 测试
newman run "$COLLECTION_FILE" \
    -r html \
    --reporter-html-export "$REPORT_FILE" \
    --timeout-request 30000 \
    --delay-request 500

# 检查测试结果
if [ $? -eq 0 ]; then
    echo ""
    echo "[SUCCESS] 测试完成！报告已生成：$REPORT_FILE"
else
    echo ""
    echo "[WARNING] 测试完成，但部分用例可能失败，请查看报告"
fi

echo ""
echo "========================================"
echo "  测试结束"
echo "========================================"

# 打开报告（如果在图形界面环境）
if [ -f "$REPORT_FILE" ]; then
    echo "报告文件位置: $REPORT_FILE"
    # 尝试在不同系统打开报告
    if command -v xdg-open &> /dev/null; then
        xdg-open "$REPORT_FILE"
    elif command -v open &> /dev/null; then
        open "$REPORT_FILE"
    elif command -v start &> /dev/null; then
        start "$REPORT_FILE"
    fi
fi
