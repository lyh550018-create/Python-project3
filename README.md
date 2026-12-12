# Blog —— Django 博客系统（Python 程序设计 项目三）

本项目对应教科书 19-1 Blog 与 19-5 Protected Blog 两次练习：所有帖子公开可读，发帖、编辑等写操作受登录与作者归属保护。

## 功能清单

- 帖子模型 `BlogPost`：`title`、`text`、`date_added`（自动时间戳）、`owner`（外键关联用户）
- 首页按发布时间先后（chronological order）公开列出全部帖子，未登录也可浏览
- 账号系统：注册（`UserCreationForm`，注册后自动登录）、登录、退出（Django 内置 auth）
- 发帖：仅登录用户可用；保存时自动把当前登录用户记为作者
- 编辑：仅作者本人可编辑；编辑视图在**处理表单之前**校验归属，非作者一律返回 404
- admin 后台：帖子列表展示标题、作者、时间，超级用户可管理

## 目录结构

```
Blog/
├── manage.py              # Django 管理命令入口
├── requirements.txt       # 依赖清单
├── db.sqlite3             # 演示数据库（内置 admin/test 两个账号与 4 篇示例帖）
├── Blog/                  # 项目全局配置
│   ├── settings.py        #   应用注册、模板、登录跳转等设置
│   └── urls.py            #   总路由（admin / accounts / blogs 分发）
├── blogs/                 # 帖子业务
│   ├── models.py          #   BlogPost 模型
│   ├── views.py           #   首页 / 发帖 / 编辑三个视图
│   ├── forms.py           #   BlogPostForm（标题 + 正文）
│   ├── admin.py           #   后台注册与列表列配置
│   ├── urls.py            #   帖子相关路由
│   ├── migrations/        #   数据库迁移记录
│   └── templates/blogs/   #   base / index / new_post / edit_post 模板
└── accounts/              # 账号业务
    ├── views.py           #   注册视图
    ├── urls.py            #   内置 auth 路由 + 注册路由
    └── templates/registration/   # login / register 模板
```

（未列出的 asgi.py、wsgi.py、apps.py、tests.py、migrations 等为 startproject 与 startapp 自动生成的脚手架文件。）

## 环境要求

- Python 3.13（开发环境实测 3.13.14）
- Django 5.2.20（见 `requirements.txt`）
- 数据库：SQLite（随 Python 内置，无需安装）

## 安装与运行

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

浏览器打开 <http://127.0.0.1:8000/>。国内网络安装依赖可走镜像：

```bash
pip install -r requirements.txt -i https://mirrors.aliyun.com/pypi/simple/
```

## 演示账号

仓库内置的 `db.sqlite3` 已包含两个账号与 4 篇示例帖子，开箱即可演示：

| 用户名 | 角色 | 用途 |
|---|---|---|
| admin | 超级用户 | 可进 `/admin/` 后台；示例帖子作者，演示“编辑自己的帖子” |
| test | 普通用户 | 演示“登录后可发帖、但不能编辑别人的帖子” |

密码为提交者本地演示所设，未随仓库公开。首次演示前建议分别重置两个账号的密码：

```bash
python manage.py changepassword admin
python manage.py changepassword test
```

也可以直接在网站“注册”页新建自己的账号。

## 页面路由

| 路径 | 说明 |
|---|---|
| `/` | 首页：全部帖子（按发布时间顺序） |
| `/new_post/` | 发帖（需登录） |
| `/edit_post/<id>/` | 编辑帖子（需登录且为作者本人） |
| `/accounts/register/` | 注册 |
| `/accounts/login/`、`/accounts/logout/` | 登录、退出 |
| `/admin/` | 后台管理（超级用户） |
