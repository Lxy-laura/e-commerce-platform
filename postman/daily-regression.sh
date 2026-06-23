#!/bin/bash

# 每日回归测试脚本
# 用法: ./daily-regression.sh
# 建议用 cron 定时执行: 0 2 * * * /workspace/postman/daily-regression.sh

# 配置
REPORT_DIR="/workspace/postman/reports/daily"
COLLECTION="/workspace/postman/e-commerce-api.json"
ENV="/workspace/postman/environments/test.env.json"
LOG_FILE="/workspace/postman/reports/daily/daily-regression.log"

# 创建报告目录
mkdir -p "$REPORT_DIR"

# 记录开始时间
echo "========================================" | tee -a "$LOG_FILE"
echo "回归测试开始: $(date)" | tee -a "$LOG_FILE"
echo "========================================" | tee -a "$LOG_FILE"

# 生成报告文件名（带时间戳）
TIMESTAMP=$(date +"%Y%m%d-%H%M%S")
HTML_REPORT="$REPORT_DIR/regression-$TIMESTAMP.html"
JSON_REPORT="$REPORT_DIR/regression-$TIMESTAMP.json"

# 运行 Newman
newman run "$COLLECTION" \
  -e "$ENV" \
  -r html,json \
  --reporter-html-export "$HTML_REPORT" \
  --reporter-json-export "$JSON_REPORT" \
  --timeout-request 30000 \
  --delay-request 500 >> "$LOG_FILE" 2>&1

# 检查结果
if [ $? -eq 0 ]; then
    RESULT="✅ 通过"
    echo "[SUCCESS] 回归测试通过" | tee -a "$LOG_FILE"
else
    RESULT="❌ 失败"
    echo "[FAIL] 回归测试失败" | tee -a "$LOG_FILE"
fi

# 记录结束时间和结果
echo "回归测试结束: $(date)" | tee -a "$LOG_FILE"
echo "测试结果: $RESULT" | tee -a "$LOG_FILE"
echo "报告路径: $HTML_REPORT" | tee -a "$LOG_FILE"
echo "========================================" | tee -a "$LOG_FILE"

# 发送通知（可选，根据实际情况配置）
if [ "$RESULT" = "❌ 失败" ]; then
    # 发送邮件或钉钉通知
    echo "发现失败用例，请查看报告: $HTML_REPORT"
fi

exit 0
