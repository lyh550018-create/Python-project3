# Python-project3 小项目三

用 Django 写一个博客网站，对应教科书的 19-1 Blog 和 19-5 Protected Blog 两次练习。帖子全部公开可读，不需要登录；发帖要先登录，保存时自动把当前用户记为作者；编辑只有作者本人能做，视图在处理表单之前先校验归属，非作者一律 404。

## 代码结构

请求流程：浏览器 → Blog/urls.py 总路由 → 各 app 的 urls.py → views.py 经 ORM 查库 → templates 渲染。

目录树：

```text
Python-project3/
├── manage.py              # Django 管理命令入口
├── requirements.txt       # 依赖清单
├── db.sqlite3             # 演示数据库（admin/test 两个账号 + 4 篇示例帖）
├── Blog/                  # 项目全局配置
│   ├── settings.py        # 应用注册、时区、登录跳转
│   └── urls.py            # 总路由（admin / accounts / blogs）
├── blogs/                 # 帖子业务
│   ├── models.py          # BlogPost：title、text、date_added、owner
│   ├── views.py           # 首页 / 发帖 / 编辑三个视图
│   ├── forms.py           # BlogPostForm（标题 + 正文）
│   ├── admin.py           # 后台注册，列表列为标题、作者、时间
│   ├── urls.py            # 帖子相关路由
│   ├── migrations/        # 迁移记录
│   └── templates/blogs/   # base / index / new_post / edit_post
├── accounts/              # 账号业务
│   ├── views.py           # 注册视图（UserCreationForm，注册后自动登录）
│   ├── urls.py            # 内置 auth 路由 + 注册路由
│   └── templates/registration/   # login / register
└── report/                # 实验报告 PDF 与 LaTeX 源
```

asgi.py、wsgi.py、apps.py、tests.py 这些是 startproject 和 startapp 自动生成的脚手架，没有改动。

views.py 里三个视图：

- index：全部帖子按发布时间正序（chronological order）列出，匿名可读。
- new_post：登录才能进；GET 给空表单，POST 校验通过后 save(commit=False) 补上 owner 再保存，重定向回首页。
- edit_post：先 get_object_or_404 取帖、比对 owner，非作者抛 404，通过之后才处理表单——顺序就是 19-5 的要求。

页面：

- /：首页，公开
- /new_post/：发帖，需登录
- /edit_post/<id>/：编辑，需登录且为作者
- /accounts/register/、/accounts/login/、/accounts/logout/：注册、登录、退出
- /admin/：后台，超级用户

## 依赖清单

见 requirements.txt，只有 Django 和它依赖的 asgiref、sqlparse、tzdata。

## 数据

db.sqlite3 随仓库提供，里面有 admin（超级用户）和 test（普通用户）两个账号、4 篇示例帖，打开就能演示。密码未公开，演示前先各重置一次：

```bash
python manage.py changepassword admin
python manage.py changepassword test
```

## 运行

在仓库根目录执行：

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

浏览器打开 http://127.0.0.1:8000/。国内网络装依赖可以走镜像：pip install -r requirements.txt -i https://mirrors.aliyun.com/pypi/simple/

实验报告在 report/项目三-实验报告.pdf。
