# Newman 回归测试实战指南

## 一、什么是回归测试？

回归测试（Regression Testing）是指：**修改代码后，重新运行之前已经通过测试的功能，确保修改没有破坏现有功能**。

### 典型场景

1. **修复 Bug 后** - 验证修复没有引入新问题
2. **新增功能后** - 确保新功能没有破坏老功能
3. **代码重构后** - 确保重构没有改变业务逻辑
4. **上线前** - 全量回归确保发布质量

---

## 二、Newman 回归测试实战

### 基础命令

```bash
# 运行全部测试
newman run collection.json -r html --reporter-html-export report.html

# 只运行某个文件夹（模块）
newman run collection.json --folder "用户模块" -r html

# 使用指定环境
newman run collection.json -e test.env.json -r html

# 失败时立即停止
newman run collection.json --bail -r html
```

### 常用参数

| 参数 | 说明 | 示例 |
|------|------|------|
| `--folder` | 只运行指定文件夹 | `--folder "用户模块"` |
| `-e` | 环境变量文件 | `-e test.env.json` |
| `-g` | 全局变量文件 | `-g globals.json` |
| `--bail` | 失败立即停止 | `--bail` |
| `--insecure` | 忽略 SSL 错误 | `--insecure` |
| `-n` | 迭代次数 | `-n 3` |
| `--timeout-request` | 请求超时 | `--timeout-request 30000` |
| `--delay-request` | 请求间隔 | `--delay-request 1000` |

---

## 三、实战脚本

### 1. 快速回归（只测核心接口）

```bash
#!/bin/bash
# quick-regression.sh - 快速回归，3分钟完成

newman run /workspace/postman/e-commerce-api.json \
  --folder "用户模块" \
  --folder "商品模块" \
  --folder "订单模块" \
  -r html \
  --reporter-html-export /workspace/postman/reports/quick-$(date +%Y%m%d).html
```

### 2. 完整回归（全量测试）

```bash
#!/bin/bash
# full-regression.sh - 完整回归，10-15分钟

TIMESTAMP=$(date +"%Y%m%d-%H%M%S")

newman run /workspace/postman/e-commerce-api.json \
  -e /workspace/postman/environments/test.env.json \
  -r html,json,junit \
  --reporter-html-export /workspace/postman/reports/full-$TIMESTAMP.html \
  --reporter-json-export /workspace/postman/reports/full-$TIMESTAMP.json \
  --reporter-junit-export /workspace/postman/reports/full-$TIMESTAMP.xml \
  --timeout-request 30000 \
  --delay-request 500

if [ $? -eq 0 ]; then
  echo "✅ 回归测试通过"
else
  echo "❌ 回归测试失败，请查看报告"
  exit 1
fi
```

### 3. 每日定时回归

编辑 crontab：

```bash
crontab -e
```

添加以下内容（每天凌晨2点执行）：

```
# 每天凌晨2点执行回归测试
0 2 * * * /workspace/postman/daily-regression.sh >> /workspace/postman/reports/daily/cron.log 2>&1
```

---

## 四、回归测试报告解读

### HTML 报告包含

1. **摘要信息**
   - 总请求数
   - 通过/失败数
   - 总耗时

2. **请求详情**
   - 每个接口的状态（PASS/FAIL）
   - 响应时间
   - 响应大小

3. **失败详情**
   - 失败的接口
   - 失败原因（断言错误）
   - 请求/响应详情

### JUnit XML 报告

用于 CI/CD 集成：

```xml
<testsuite name="Postman" tests="14" failures="1" time="2345ms">
  <testcase classname="用户登录" name="登录成功" time="123ms"/>
  <testcase classname="商品查询" name="查询商品列表" time="89ms">
    <failure message="Expected 200 but got 500">...</failure>
  </testcase>
</testsuite>
```

---

## 五、回归测试最佳实践

### 1. 分层测试

```
快速回归（3分钟）
├── 用户登录 ✅
├── 核心业务接口 ✅
└── 高风险接口 ✅

完整回归（15分钟）
├── 所有接口 ✅
├── 异常场景 ✅
└── 边界测试 ✅
```

### 2. 测试数据隔离

- 使用独立的测试数据库
- 测试前清理数据
- 测试后数据回滚

### 3. 失败处理

```bash
# 失败时发送通知
if [ $? -ne 0 ]; then
  # 发送钉钉/邮件通知
  curl -X POST "https://oapi.dingtalk.com/robot/send?access_token=xxx" \
    -H "Content-Type: application/json" \
    -d '{"msgtype":"text","text":{"content":"回归测试失败！请查看报告"}}'
fi
```

### 4. 版本管理

```bash
# 按版本归档报告
VERSION="v1.2.3"
REPORT_DIR="/workspace/postman/reports/$VERSION"
mkdir -p "$REPORT_DIR"

newman run collection.json -r html \
  --reporter-html-export "$REPORT_DIR/regression.html"
```

---

## 六、面试回答模板

**Q: 你如何做回归测试？**

> 我使用 **Newman** 做接口回归测试，具体流程是：
>
> 1. **提前准备**：在 Postman 中维护完整的接口测试集合，包含断言脚本，每个接口的正向和异常场景都覆盖到
>
> 2. **分层执行**：
>    - **快速回归**：只测核心接口，3分钟左右完成
>    - **完整回归**：全量接口测试，包含所有模块，10-15分钟
>
> 3. **命令行执行**：
> ```bash
> newman run collection.json -r html \
>   --reporter-html-export report-$(date +%Y%m%d).html
> ```
>
> 4. **定时任务**：用 cron 设置每日凌晨自动执行，生成的报告归档保存
>
> 5. **失败处理**：失败后自动发送通知，相关开发及时修复后重新执行
>
> 这样每次代码更新后，我只需要跑一遍回归测试，就能快速确认没有引入新问题，效率比手工测试高很多。

---

## 七、常用命令速查

```bash
# 基本运行
newman run collection.json

# 指定环境
newman run collection.json -e env.json

# 只运行某个文件夹
newman run collection.json --folder "用户模块"

# 生成 HTML 报告
newman run collection.json -r html --reporter-html-export report.html

# 生成多种报告
newman run collection.json -r html,json,junit

# 失败停止
newman run collection.json --bail

# 设置超时
newman run collection.json --timeout-request 30000

# 设置请求间隔
newman run collection.json --delay-request 1000

# 迭代运行
newman run collection.json -n 3
```
