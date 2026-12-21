# JWT 用户认证 API

基于 FastAPI + Tortoise ORM 的用户认证服务，实现注册、登录、JWT 鉴权与受保护接口。

## 技术栈

- FastAPI：Web 框架与路由
- Tortoise ORM：异步 ORM，操作 MySQL
- Aerich：数据库迁移
- JWT（python-jose）：无状态登录令牌
- bcrypt（passlib）：密码哈希存储
- OAuth2PasswordBearer：从请求头解析 token

## 项目结构

```
project_one/
├── main.py          # 路由层：4 个接口
├── auth.py          # 工具层：密码加密、token 生成与验证、鉴权依赖
├── models.py        # 数据层：User 表模型
├── settings.py      # 配置层：数据库连接（从 .env 读取）
├── requirements.txt # 依赖清单
└── .env.example     # 环境变量模板
```

## 本地运行

```bash
pip install -r requirements.txt
cp .env.example .env    # 然后按你的数据库修改 .env
```

在上一级目录启动（因为导入用的是 `project_one.xxx`）：

```bash
cd ..
uvicorn project_one.main:app --reload
```

打开 http://127.0.0.1:8000/docs 查看接口文档。

## 接口

| 方法 | 路径 | 说明 | 是否需要登录 |
| --- | --- | --- | --- |
| POST | /register | 注册，密码 bcrypt 加密后入库 | 否 |
| POST | /login | 登录，返回 access_token | 否 |
| GET | /me | 获取当前登录用户 | 是 |
| GET | /public | 公开接口示例 | 否 |

## 鉴权用法

1. 调 `/login` 拿到 `access_token`
2. 在 `/docs` 右上角点 Authorize，填入 token
3. 之后访问 `/me`，Swagger 自动在请求头加 `Authorization: Bearer <token>`

不传 token 访问 `/me` 返回 401；token 过期或签名错误同样返回 401。

## 数据库迁移

```bash
aerich init -t settings.TORTOISE_ORM   # 首次初始化
aerich init-db                          # 生成初始迁移并建表
aerich migrate -m "改动说明"            # 改模型后生成迁移
aerich upgrade                          # 执行迁移
```
