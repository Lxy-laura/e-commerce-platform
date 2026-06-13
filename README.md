🎯 前置准备：环境要求
在开始之前，确保已安装以下软件：
必需软件清单
软件	版本要求	用途	下载地址
JDK	17 或更高	运行后端 Java 代码	Oracle JDK 或 OpenJDK
MySQL	5.7 或更高	数据库服务	MySQL Community
Node.js	14 或更高	运行前端 Vue 项目	Node.js 官网
Maven	3.6 或更高	构建后端项目	Maven 官网
IntelliJ IDEA	2021+（推荐）	Java 开发工具	JetBrains 官网
Git（可选）	任意版本	版本控制	Git 官网

🔧 第一步：安装必需软件（如果还没安装）
1.1 安装 JDK 17
Windows 安装步骤：
1. 访问Oracle JDK 下载页面
2. 选择 Windows x64 Installer（.exe 文件）
3. 下载并双击运行安装程序
4. 按照提示安装（建议保持默认路径：C:\Program Files\Java\jdk-17）
5. 配置环境变量：
•右键"此电脑" → "属性" → "高级系统设置" → "环境变量"
•在"系统变量"中点击"新建"：
        
￮变量名：JAVA_HOME
￮变量值：C:\Program Files\Java\jdk-17（你的实际安装路径）
•找到 Path 变量，点击"编辑" → "新建" → 添加：%JAVA_HOME%\bin
•点击"确定"保存
6. 验证安装：
powershell
# 打开 PowerShell，执行：
java -version

# 应该看到类似输出：
# java version "17.0.x" ...

1.2 安装 MySQL
Windows 安装步骤：
1. 访问 MySQL 下载页面
2. 选择 Windows (x86, 64-bit), MSI Installer
3. 下载并运行安装程序
4. 选择 "Developer Default" 或 "Server only"
5. 设置 root 密码（记住这个密码！建议设为 123456）
6. 完成安装
7. 启动 MySQL 服务：
powershell
# 以管理员身份运行 PowerShell
net start mysql

# 或者在服务管理器中启动：
# Win+R → services.msc → 找到 MySQL → 右键启动
8. 验证安装：
powershell
# 登录 MySQL
mysql -u root -p

# 输入密码后，应该看到 mysql> 提示符
# 输入 exit 退出

1.3 安装 Node.js
Windows 安装步骤：
1. 访问 Node.js 官网
2. 下载 LTS（长期支持版），选择 Windows Installer (.msi)
3. 双击运行安装程序
4. 按照提示安装（保持默认选项即可）
5. 验证安装：
powershell
node -v
# 应该显示版本号，如：v18.17.0

npm -v
# 应该显示版本号，如：9.6.7

1.4 安装 Maven
方法A：使用安装包（推荐）
1. 访问 Maven 下载页面
2. 下载 Binary zip archive（apache-maven-x.x.x-bin.zip）
3. 解压到某个目录，例如：C:\Program Files\Apache\maven
4. 配置环境变量：
•新建系统变量：
        
￮变量名：MAVEN_HOME
￮变量值：C:\Program Files\Apache\maven
•编辑 Path 变量，添加：%MAVEN_HOME%\bin
5. 验证安装：
powershell
mvn -version

# 应该看到 Maven 版本信息
方法B：IDEA 自带 Maven（更简单）
如果你使用 IntelliJ IDEA Ultimate 或 Community 版，它已经内置了 Maven，可以跳过手动安装。

1.5 安装 IntelliJ IDEA
1. 访问 JetBrains 官网
2. 选择 Community（社区版，免费） 或 Ultimate（旗舰版，付费）
3. 下载 Windows 安装程序
4. 运行安装程序，按照提示安装
5. 首次启动时，可以选择导入设置或跳过

📦 第二步：准备项目文件
2.1 获取项目备份
你有两种方式获取项目：
方式A：从备份恢复（如果你已经有备份）
1. 将备份文件夹复制到新电脑，例如：D:\项目\电商平台项目_20260613\
2. 确认包含以下文件和文件夹：
plain
D:\项目\电商平台项目_20260613\
├── springboot\              （后端代码）
├── vue\                     （前端代码）
├── database\                （数据库备份）
│   └── bli_mall_backup.sql
└── sql\                     （SQL脚本）
    └── bli_mall.sql
方式B：从 Git 仓库克隆（如果有远程仓库）
powershell
# 创建项目目录
mkdir D:\项目
cd D:\项目

# 克隆仓库
git clone https://github.com/你的用户名/e-commerce-platform.git

# 进入项目目录
cd e-commerce-platform
2.2 整理项目结构
为了便于管理，建议将项目整理为以下结构：
plain
D:\项目\电商平台\
├── backend\          （后端代码，从 springboot 复制过来）
│   ├── src\
│   ├── pom.xml
│   └── files\
├── frontend\         （前端代码，从 vue 复制过来）
│   ├── src\
│   ├── package.json
│   └── ...
└── database\         （数据库相关文件）
    └── bli_mall_backup.sql
操作步骤：
powershell
# 创建主目录
mkdir D:\项目\电商平台

# 复制后端代码
xcopy "D:\项目\电商平台项目_20260613\springboot" "D:\项目\电商平台\backend" /E /I /Y

# 复制前端代码
xcopy "D:\项目\电商平台项目_20260613\vue" "D:\项目\电商平台\frontend" /E /I /Y

# 复制数据库备份
mkdir D:\项目\电商平台\database
copy "D:\项目\电商平台项目_20260613\database\bli_mall_backup.sql" "D:\项目\电商平台\database\"

💾 第三步：恢复数据库
3.1 导入数据库备份
powershell
# 进入数据库备份目录
cd D:\项目\电商平台\database

# 导入数据库（PowerShell 语法）
Get-Content "bli_mall_backup.sql" | mysql -u root -p

# 系统会提示你输入密码，输入你安装 MySQL 时设置的 root 密码
如果出现错误，尝试以下方法：
方法1：使用完整路径的 mysql 命令
powershell
# 找到 mysql.exe 的路径（通常在 MySQL 安装目录的 bin 文件夹）
"C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe" -u root -p < "D:\项目\电商平台\database\bli_mall_backup.sql"
方法2：在 MySQL 命令行中使用 source
powershell
# 登录 MySQL
mysql -u root -p

# 在 mysql> 提示符下执行
source D:/项目/电商平台/database/bli_mall_backup.sql

# 注意：路径使用正斜杠 /
3.2 验证数据库是否恢复成功
powershell
# 登录 MySQL
mysql -u root -p

# 查看数据库列表
SHOW DATABASES;
# 应该能看到 bli_mall

# 切换到 bli_mall 数据库
USE bli_mall;

# 查看表列表
SHOW TABLES;
# 应该看到 7 张表：user, goods, type, orders, collect, carousel, notice

# 查看用户数据
SELECT * FROM user;
# 应该能看到 admin、tom、jerry 等用户

# 退出 MySQL
exit
✅ 如果能看到这些数据，说明数据库恢复成功！

☕ 第四步：配置和启动后端（Spring Boot）
4.1 用 IDEA 打开后端项目
1. 启动 IntelliJ IDEA
2. 点击 "Open"（打开项目）
3. 导航到：D:\项目\电商平台\backend
4. 点击 "OK"
4.2 等待 Maven 加载依赖
IDEA 会自动检测到这是一个 Maven 项目，并开始：
•读取 pom.xml
•下载所有依赖包
•建立项目索引
你会看到：
•右下角有进度条："Downloading dependencies..." 或 "Indexing..."
•底部状态栏显示 Maven 同步进度
耐心等待，首次加载可能需要 5-15 分钟（取决于网络速度）。
4.3 检查 JDK 配置
1. 点击File → Project Structure（或按 Ctrl+Alt+Shift+S）
2. 选择左侧的 Project
3. 检查 SDK 字段：
•应该是 17 或更高版本
•如果显示 <No SDK> 或版本不对，点击下拉菜单选择正确的 JDK
•如果没有可用的 JDK，点击 "Add SDK" → "Download JDK"，选择版本 17，点击下载
4. 检查 Language level：
•应该选择 17 - Sealed types, always-strict floating-point semantics
5. 点击 "Apply" → "OK"
4.4 检查 Maven 配置
1. 点击 File → Settings（或按 Ctrl+Alt+S）
2. 导航到：Build, Execution, Deployment → Build Tools → Maven
3. 检查：
•Maven home path：应该指向你的 Maven 安装目录（或使用 Bundled Maven）
•User settings file：可以使用默认的 settings.xml
•Local repository：本地仓库路径（通常是 C:\Users\你的用户名\.m2\repository）
4. 如果需要配置国内镜像（加速下载），编辑 settings.xml：
找到 Maven 的settings.xml 文件（通常在 C:\Users\你的用户名\.m2\settings.xml），添加：
xml
<mirrors>
    <mirror>
        <id>aliyun</id>
        <mirrorOf>central</mirrorOf>
        <name>Aliyun Maven Mirror</name>
        <url>https://maven.aliyun.com/repository/public</url>
    </mirror>
</mirrors>
5. 点击 "Apply" → "OK"
4.5 修改数据库配置（如果需要）
打开 src/main/resources/application.yml，检查数据库配置：
yaml
spring:
  datasource:
    driver-class-name: com.mysql.cj.jdbc.Driver
    url: jdbc:mysql://localhost:3306/bli_mall?useSSL=false&useUnicode=true&characterEncoding=UTF-8&serverTimezone=GMT%2b8
    username: root
    password: 123456  # ← 如果你的 MySQL 密码不是 123456，修改这里
如果你的 MySQL 密码不同，修改 password 字段的值。
4.6 解决可能的编译错误
问题1：找不到某些类或包
原因：Maven 依赖未完全下载
解决：
1. 右键点击项目根目录 → Maven → Reload project
2. 或者点击右侧 Maven 面板的刷新按钮
3. 等待重新下载依赖
问题2：Lombok 相关错误
如果你的项目使用了 Lombok，需要安装 IDEA 插件：
1. File → Settings → Plugins
2. 搜索 "Lombok"
3. 点击 "Install"
4. 重启 IDEA
4.7 启动后端
方法A：使用 IDEA 运行按钮（推荐）
1. 在项目结构中找到：src/main/java/com/example/springboot/SpringbootApplication.java
2. 打开这个文件
3. 右键点击类中的任意位置
4. 选择 "Run 'SpringbootApplication'"
5. 或者点击类名左边的绿色三角形 ▶️
你会看到：
•底部出现 "Run" 窗口
•显示启动日志
•最后显示：Started SpringbootApplication in X.XXX seconds
方法B：使用 Maven 命令
1. 打开 IDEA 底部的 Terminal（终端）
2. 输入：
bash
mvn spring-boot:run
3. 按回车
你会看到类似的启动日志。
4.8 验证后端启动成功
检查1：查看控制台输出
在 "Run" 窗口中，最后几行应该显示：
plain
Started SpringbootApplication in 5.123 seconds (JVM running for 6.456)
检查2：访问后端接口
打开浏览器，访问：
plain
http://localhost:9999
你应该能看到一些 JSON 响应或欢迎页面。
或者测试具体接口：
plain
http://localhost:9999/user/login
如果返回 JSON 数据，说明后端正常运行！✅

🌐 第五步：配置和启动前端（Vue）
5.1 用 IDEA 或 VSCode 打开前端项目
方案A：使用 IDEA（推荐，统一管理）
1. 不要关闭后端的 IDEA 窗口
2. 再次启动 IDEA（从桌面图标或任务栏）
3. 点击 "Open"
4. 导航到：D:\项目\电商平台\frontend
5. 点击 "OK"
现在你有两个 IDEA 窗口：一个运行后端，一个运行前端。
方案B：使用 VSCode（更轻量）
1. 启动 VSCode
2. 点击 File → Open Folder
3. 选择：D:\项目\电商平台\frontend
4. 点击 "选择文件夹"
5.2 安装前端依赖（必须！）
无论使用哪种编辑器，都需要执行这一步。
在 IDEA 中：
1. 打开底部的 Terminal（终端）
2. 输入：
bash
npm install
3. 按回车
在 VSCode 中：
1. 打开终端：Terminal → New Terminal（或按 Ctrl+`）
2. 输入：
bash
npm install
3. 按回车
在 PowerShell 中：
powershell
cd D:\项目\电商平台\frontend
npm install
你会看到：
•开始下载依赖包
•显示进度条或百分比
•最后显示：added XXX packages in XXs
这个过程需要几分钟，首次安装可能需要 3-10 分钟（取决于网络和依赖数量）。
5.3 解决 npm install 可能的问题
问题1：下载速度很慢
原因：默认使用国外 NPM 源
解决：使用淘宝镜像
bash
# 设置淘宝镜像
npm config set registry https://registry.npmmirror.com

# 重新安装
npm install
问题2：权限错误
错误信息：EPERM: operation not permitted
解决：
1. 以管理员身份运行 PowerShell 或 CMD
2. 或者清除 npm 缓存：
bash
npm cache clean --force
npm install
问题3：Node.js 版本不兼容
错误信息：Unsupported engine 或某些包安装失败
解决：
1. 检查 Node.js 版本：
bash
node -v
2. 如果版本太低（< 14），去 Node.js 官网 下载最新 LTS 版本
3. 删除 node_modules 文件夹和 package-lock.json
4. 重新执行 npm install
5.4 启动前端开发服务器
依赖安装完成后，继续执行：
bash
npm run serve
按回车。
你会看到：
plain
App running at:
  - Local:   http://localhost:8080/
  - Network: http://192.168.x.x:8080/

Note that the development build is not optimized.
To create a production build, run npm run build.
这表示前端已成功启动！ ✅
5.5 访问前端页面
打开浏览器（Chrome、Edge、Firefox 等），访问：
plain
http://localhost:8080
你应该能看到登录页面！

🎉 第六步：登录并测试系统
6.1 登录系统
在登录页面输入：
管理员账号：
•用户名：admin
•密码：123
•点击"登录"
或普通用户账号：
•用户名：tom 或 jerry
•密码：123
•点击"登录"
6.2 测试功能
登录后，测试以下功能是否正常：
管理员功能：
•✅ 查看首页统计图表
•✅ 查看公告信息（应该美观显示，没有 HTML 代码）
•✅ 进入"信息管理 → 商品分类信息"，查看分类列表
•✅ 进入"信息管理 → 商品信息"，查看商品列表
•✅ 进入"信息管理 → 轮播图信息"，查看轮播图
•✅ 进入"信息管理 → 订单信息"，查看订单列表
•✅ 进入"信息管理 → 公告信息"，查看、编辑、新增公告
用户功能：
•✅ 查看首页商品列表
•✅ 点击商品查看详情
•✅ 加入购物车
•✅ 提交订单
•✅ 查看我的订单
•✅ 查看我的收藏
6.3 检查图片是否正常显示
浏览商品列表，确认商品图片能正常显示。
如果图片显示 404：
•1. 检查后端 FileController.java 中的 ROOT_PATH 配置
•2. 确认 springboot/files 目录中有图片文件
•3. 重启后端服务

🔍 第七步：常见问题排查
问题1：后端启动失败
症状：
控制台显示红色错误信息，服务无法启动
可能原因和解决：
原因1：端口被占用
错误信息：Port 9999 is already in use
解决：
powershell
# 查找占用端口的进程
netstat -ano | findstr :9999

# 杀死进程（PID 是最后一列的数字）
taskkill /F /PID 12345

# 或者修改 application.yml 中的端口
server:
  port: 9998  # 改成其他端口
原因2：数据库连接失败
错误信息：Communications link failure 或 Access denied
解决：
1. 检查 MySQL 服务是否启动：
powershell
sc query mysql
2. 检查 application.yml 中的数据库配置（用户名、密码、端口）
3. 确认数据库 bli_mall 存在：
sql
SHOW DATABASES;
原因3：缺少依赖
错误信息：ClassNotFoundException 或 NoClassDefFoundError
解决：
1. 右键项目 → Maven → Reload project
2. 等待依赖下载完成
3. 重新启动
问题2：前端启动失败
症状：
npm run serve 报错
可能原因和解决：
原因1：端口被占用
错误信息：Port 8080 is already in use
解决：
powershell
# 查找占用端口的进程
netstat -ano | findstr :8080

# 杀死进程
taskkill /F /PID 12345

# 或修改 vue.config.js 中的端口
module.exports = {
  devServer: {
    port: 8081  # 改成其他端口
  }
}
原因2：缺少依赖
错误信息：Cannot find module 'xxx'
解决：
bash
# 删除 node_modules 和 package-lock.json
Remove-Item -Recurse -Force node_modules
Remove-Item package-lock.json

# 重新安装
npm install
原因3：Node.js 版本问题
解决：升级到 Node.js 14 或更高版本
问题3：前后端通信失败
症状：
前端能打开，但无法登录或加载数据
可能原因和解决：
原因1：后端未启动
解决：确认后端的 IDEA 窗口中，服务正在运行（绿色播放按钮）
原因2：跨域问题
检查后端是否有 CORS 配置（项目中已有 CorsConfig.java）
原因3：API 地址错误
检查前端的request.js 或配置文件中的后端地址是否为：
javascript
baseURL: 'http://localhost:9999'
问题4：图片无法显示
症状：
商品图片显示为空白或 404
解决：
1. 检查后端文件路径配置：
打开 FileController.java，确认第 30 行：
java
private static final String ROOT_PATH = System.getProperty("user.dir") + File.separator + "springboot" + File.separator + "files";
如果项目路径改变，可能需要调整为：
java
private static final String ROOT_PATH = "D:\\项目\\电商平台\\backend\\files";
2. 检查文件是否存在：
powershell
dir D:\项目\电商平台\backend\files
3. 重启后端服务

📝 第八步：创建快速启动脚本（可选）
为了方便以后快速启动，可以创建批处理脚本。
8.1 创建后端启动脚本
在 D:\项目\电商平台\backend\ 目录创建 start-backend.bat：
batch
@echo off
chcp 65001 >nul
echo ========================================
echo    启动后端服务
echo ========================================
echo.
echo 正在启动 Spring Boot 后端...
echo.
mvn spring-boot:run
pause
8.2 创建前端启动脚本
在 D:\项目\电商平台\frontend\ 目录创建 start-frontend.bat：
batch
@echo off
chcp 65001 >nul
echo ========================================
echo    启动前端服务
echo ========================================
echo.
echo 正在启动 Vue 前端...
echo.
npm run serve
pause
8.3 创建一键启动脚本
在项目根目录 D:\项目\电商平台\ 创建 start-all.bat：
batch
@echo off
chcp 65001 >nul
echo ========================================
echo    电商平台项目一键启动
echo ========================================
echo.

REM 检查 MySQL 服务
sc query mysql | findstr "RUNNING" >nul
if %errorlevel% neq 0 (
    echo [INFO] MySQL 服务未启动，正在启动...
    net start mysql
    timeout /t 3 >nul
)

echo [STEP 1/3] 启动后端服务...
start "后端服务" cmd /k "cd backend && mvn spring-boot:run"
timeout /t 10 >nul

echo [STEP 2/3] 启动前端服务...
start "前端服务" cmd /k "cd frontend && npm run serve"
timeout /t 5 >nul

echo [STEP 3/3] 打开浏览器...
start http://localhost:8080

echo.
echo ========================================
echo    启动完成！
echo ========================================
echo.
echo 后端地址: http://localhost:9999
echo 前端地址: http://localhost:8080
echo.
echo 默认账号:
echo   管理员: admin / 123
echo   用户: tom / 123
echo.
pause
使用方法：
1. 双击运行 start-all.bat
2. 等待两个命令行窗口弹出
3. 浏览器自动打开登录页面
注意：这个脚本假设你已经：
•✅ 恢复了数据库
•✅ 用 IDEA 打开了后端项目（Maven 依赖已下载）
•✅ 用 IDEA 打开了前端项目（npm 依赖已安装）

✅ 第九步：验证项目运行正常
9.1 检查清单
检查项	状态	说明
MySQL 服务	✅ 运行中	`sc query mysql` 显示 RUNNING
数据库 bli_mall	✅ 存在	`SHOW DATABASES;` 能看到
后端服务	✅ 运行中	IDEA 中显示 Started
前端服务	✅ 运行中	Terminal 显示 App running
登录页面	✅ 可访问	http://localhost:8080
管理员登录	✅ 成功	admin / 123
用户登录	✅ 成功	tom / 123
商品列表	✅ 显示正常	图片和文字都正常
公告信息	✅ 美观显示	无 HTML 代码
图片上传	✅ 正常工作	能上传和显示图片
9.2 性能检查
•后端启动时间：< 10 秒
•前端启动时间：< 30 秒
￮页面加载速度：流畅
￮API 响应时间：< 1 秒

🎓 第十步：后续维护建议
10.1 定期备份数据库
每周或每次重要修改后备份：
powershell
# 创建备份目录
mkdir D:\项目备份

# 备份数据库
mysqldump -u root -p123456 --single-transaction --databases bli_mall > "D:\项目备份\bli_mall_$(Get-Date -Format 'yyyyMMdd').sql"
10.2 更新依赖
定期检查并更新依赖：
后端：
bash
cd backend
mvn versions:display-dependency-updates
前端：
bash
cd frontend
npm outdated
npm update
