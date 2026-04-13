\# e-commerce platform



\#### 介绍

基于 Spring Boot + Vue.js 的电商平台脚手架项目，提供完整的商品管理、用户认证、订单管理、轮播图管理等核心功能，适合快速搭建电商类应用。



\#### 软件架构

\*\*前端技术栈：\*\*

\- Vue.js 2.6.14

\- Vue Router 3.5.1

\- Element UI 2.15.13

\- Axios 1.4.0

\- wangeditor 富文本编辑器

\- ECharts 5.6.0 数据可视化



\*\*后端技术栈：\*\*

\- Spring Boot 3.5.7



\- MyBatis-Plus 3.5.14

\- MySQL 数据库

\- JWT 用户认证

\- Hutool 5.8.18 工具类库

\- Lombok 简化代码



\*\*项目结构：\*\*

code-scaffold/ 

├── springboot/ # 后端项目 

│├── src/main/java/ # Java 源码 

│ ├── src/main/resources/ # 配置文件 

│ └── pom.xml # Maven 配置 

├── vue/ # 前端项目 

│ ├── src/ # Vue 源码 

│ └── package.json # npm 配置

└── sql/ # 数据库脚本

└── code\_scaffold.sql

\#### 安装教程



\*\*1. 环境要求：\*\*

\- JDK 17+

\- MySQL 5.7+

\- Node.js 14+

\- Maven 3.6+



\*\*2. 数据库配置：\*\*

sql

创建数据库并导入脚本

mysql -u root -p CREATE DATABASE bli\_mall DEFAULT CHARACTER SET utf8mb4; USE bli\_mall; SOURCE sql/code\_scaffold.sql;

\*\*3. 后端启动：\*\*

进入后端目录

cd springboot

修改数据库配置（如需）

编辑 src/main/resources/application.yml

启动项目

mvn spring-boot:run

或使用 IDE 运行 SpringbootApplication.java

后端服务将运行在：http://localhost:9999



\*\*4. 前端启动：\*\*

进入前端目录

cd vue

安装依赖

npm install

启动开发服务器

npm run serve

前端访问地址：http://localhost:8080



\#### 使用说明



\*\*1. 管理员登录：\*\*

\- 访问前端地址 http://localhost:8080

\- 使用管理员账号登录进入后台管理系统



\*\*2. 后台管理功能：\*\*

\- 商品管理：商品增删改查、分类管理

\- 订单管理：订单查看与处理

\- 用户管理：用户信息管理

\- 轮播图管理：首页轮播图配置

\- 公告管理：系统公告发布

\- 收藏管理：用户收藏数据



\*\*3. 前端功能：\*\*

\- 商品浏览与搜索

\- 商品详情查看

\- 用户注册登录

\- 购物车与订单管理

\- 个人中心管理



\*\*4. 文件上传：\*\*

\- 支持图片文件上传（最大 200MB）

\- 文件存储在本地 files 目录



\#### 参与贡献



1\. Fork 本仓库

2\. 新建 Feat\_xxx 分支

3\. 提交代码

4\. 新建 Pull Request



\#### 注意事项



\*\*1. 配置修改：\*\*

\- 数据库密码：修改 `springboot/src/main/resources/application.yml` 中的 `spring.datasource.password`

\- 后端端口：默认 9999，可在配置文件中修改

\- IP 配置：修改 `application.yml` 中的 `ip` 参数



\*\*2. 依赖安装：\*\*

\- 前端首次运行需执行 `npm install`

\- 后端首次运行需执行 `mvn clean install`



\*\*3. 常见问题：\*\*

\- 端口冲突：修改配置文件中的端口号

\- 数据库连接失败：检查 MySQL 服务是否启动

\- 跨域问题：已配置 CORS，如遇问题检查 CorsConfig.java



\#### 特技



1\. 使用 Readme\_XXX.md 来支持不同的语言，例如 Readme\_en.md, Readme\_zh.md

2\. Gitee 官方博客 \[blog.gitee.com](https://blog.gitee.com)

3\. 你可以 \[https://gitee.com/explore](https://gitee.com/explore) 这个地址来了解 Gitee 上的优秀开源项目

4\. \[GVP](https://gitee.com/gvp) 全称是 Gitee 最有价值开源项目，是综合评定出的优秀开源项目

5\. Gitee 官方提供的使用手册 \[https://gitee.com/help](https://gitee.com/help)

6\. Gitee 封面人物是一档用来展示 Gitee 会员风采的栏目 \[https://gitee.com/gitee-stars/](https://gitee.com/gitee-stars/)



