# Personal Web

一个基于 Django 的个人履历与作品展示网站，支持个人信息、技能、经历、文章、联系方式和履历导出。

## 功能

- 个人履历与作品展示
- 文章详情页
- 联系表单
- 管理后台与内容管理页面
- 履历导出
- 图片上传与媒体文件展示
- SQLite 数据库
- WhiteNoise 静态文件服务
- Gunicorn 生产启动配置

## 技术栈

- Python
- Django
- SQLite
- Pillow
- Markdown
- Gunicorn
- WhiteNoise

## 目录结构

| 路径 | 说明 |
| --- | --- |
| portfolio/ | Django 项目配置、URL 和 WSGI 入口 |
| resume/ | 履历、文章、联系表单等业务应用 |
| templates/ | HTML 模板 |
| static/ | CSS 和前端静态资源 |
| media/ | 用户上传的媒体文件 |
| manage.py | Django 管理命令入口 |
| requirements.txt | Python 依赖 |
| Dockerfile | Docker 镜像构建配置 |
| docker-compose.yml | Docker Compose 配置 |
| vercel.json | Vercel 部署配置 |
| deploy_start.sh | 生产环境启动脚本 |

## 本地运行

当前推荐使用项目内虚拟环境，避免污染全局 Python：

```powershell
py -3.13 -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 127.0.0.1:8000
```

打开：

- 网站：http://127.0.0.1:8000/
- 管理后台：http://127.0.0.1:8000/admin/
- 内容管理：http://127.0.0.1:8000/manage/

如果 PowerShell 不允许激活脚本，可以直接使用虚拟环境中的 Python：

```powershell
.\\.venv\\Scripts\\python.exe -m pip install -r requirements.txt
.\\.venv\\Scripts\\python.exe manage.py migrate
.\\.venv\\Scripts\\python.exe manage.py runserver 127.0.0.1:8000
```

### Windows 启动脚本

项目包含 start_local_server.bat。该脚本当前使用固定的 Python 路径：

```text
E:\\deep_learning\\Anaconda3\\python.exe
```

如果该路径不存在，请先修改脚本中的 PYTHON_EXE，或直接使用上面的虚拟环境命令。

## 常用检查

```powershell
python manage.py check
python manage.py test
python manage.py makemigrations
python manage.py migrate
```

## 环境变量

生产或部署环境至少应通过安全的环境变量提供：

| 变量 | 作用 |
| --- | --- |
| SECRET_KEY | Django 密钥，必须使用随机值 |
| DEBUG | 是否开启调试模式，生产环境应为 False |
| ALLOWED_HOSTS | 允许访问的域名，生产环境不要使用 * |
| DATABASE_PATH | SQLite 数据库路径 |
| MEDIA_ROOT | 上传文件目录 |
| STATIC_ROOT | 静态文件收集目录 |
| SERVE_MEDIA | 是否由应用直接提供媒体文件 |

不要把真实密钥写进 Git 仓库。建议使用本地 .env 或部署平台的环境变量管理功能。

## Docker

需要本机已安装 Docker 和 Docker Compose：

```powershell
docker compose up --build
```

服务默认监听：

```text
http://127.0.0.1:8000/
```

当前 Docker 配置仅适合作为开发/演示起点。正式部署前必须：

- 替换 Compose 中的示例密钥；
- 将 ALLOWED_HOSTS 改为实际域名；
- 检查 deploy_start.sh 中的管理员初始化逻辑；
- 为数据库和媒体目录配置可靠备份；
- 不要公开提交 .env、数据库或私钥。

## Vercel

项目包含 vercel.json 和 portfolio/wsgi.py 入口，可按 Vercel Python 项目方式部署。部署前请在 Vercel 项目设置中配置：

- SECRET_KEY
- DEBUG=False
- ALLOWED_HOSTS
- 数据库和媒体文件的持久化方案

SQLite 和本地媒体目录不适合直接作为高流量生产环境的数据存储，正式部署时应评估外部数据库和对象存储。

## Git 同步

当前远程仓库：

```text
github: ssh://git@ssh.github.com:443/ug-star/personal-web.git
origin: https://gitee.com/tangrenlaotouth/personal-web.git
```

推送 GitHub：

```powershell
git add .
git commit -m "describe your change"
git push
```

推送 Gitee 备份：

```powershell
git push origin main
```

GitHub 使用 SSH over 443，不依赖 VPN 或代理软件。私钥只保留在本机，不能提交到仓库。

## 安全注意事项

- 不提交 .env、.venv、db.sqlite3、日志、上传文件、SSH 私钥或 Token。
- 生产环境不要使用固定 SECRET_KEY。
- 生产环境不要使用 ALLOWED_HOSTS=*。
- 不要直接使用包含默认管理员初始化逻辑的启动脚本上线。
- 修改依赖后重新运行 python manage.py check 和 python manage.py test。
