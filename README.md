# 恒达科技公司官网项目

## 项目简介

这是一个基于Django框架开发的企业官网项目，为恒达科技公司提供完整的网站解决方案。项目采用模块化设计，包含公司介绍、新闻动态、产品展示、服务支持、联系我们等核心功能模块。

## 功能模块

### 🏠 首页模块 (homeApp)
- 公司主页展示
- 企业形象展示
- 核心业务介绍

### 📰 新闻动态模块 (newsApp)
- **企业要闻**：公司重要新闻和公告
- **行业新闻**：相关行业动态和资讯
- **通知公告**：公司内部通知和重要公告
- 新闻列表展示和详情页面
- 新闻分类管理
- 浏览量统计

### 🏢 公司简介模块 (aboutApp)
- 公司荣誉展示
- 获奖证书管理
- 企业文化建设

### 🛍️ 产品展示模块 (productsApp)
- **家用机器人**：智能家居解决方案
- **智能监控**：安防监控系统
- **人脸识别解决方案**：生物识别技术
- 产品详情展示
- 产品图片管理
- 价格信息展示

### 🔧 服务支持模块 (serviceApp)
- 技术文档下载
- 服务资料管理
- 客户支持服务

### 📞 联系我们模块 (contactApp)
- 联系方式展示
- 客户咨询功能
- 地理位置信息

### 🔬 科研基地模块 (scienceApp)
- 科研项目展示
- 技术创新介绍
- 研发实力展示

## 技术栈

### 后端技术
- **Django 5.0.3** - Web框架
- **Python** - 编程语言
- **MySQL** - 数据库
- **DjangoUeditor** - 富文本编辑器

### 前端技术
- **Bootstrap** - UI框架
- **HTML5/CSS3** - 页面结构
- **JavaScript** - 交互功能
- **jQuery** - JavaScript库

### 开发工具
- **Django Admin** - 后台管理系统
- **SQLite** - 开发环境数据库
- **MySQL** - 生产环境数据库

## 项目结构

```
hengDaProject/
├── hengDaProject/          # 项目主配置
│   ├── settings.py         # 项目设置
│   ├── urls.py            # 主路由配置
│   └── wsgi.py            # WSGI配置
├── homeApp/               # 首页模块
├── newsApp/               # 新闻动态模块
├── aboutApp/              # 公司简介模块
├── productsApp/           # 产品展示模块
├── serviceApp/            # 服务支持模块
├── contactApp/            # 联系我们模块
├── scienceApp/            # 科研基地模块
├── DjangoUeditor/         # 富文本编辑器
├── templates/             # 全局模板
├── static/                # 静态文件
├── media/                 # 媒体文件
├── manage.py              # Django管理脚本
└── db.sqlite3             # 数据库文件
```

## 数据模型

### 新闻模型 (MyNew)
- 标题、内容、类型、发布时间
- 浏览量统计、展报图片
- 支持企业要闻、行业新闻、通知公告分类

### 产品模型 (Product)
- 产品标题、描述、类型、价格
- 发布时间、浏览量统计
- 支持家用机器人、智能监控、人脸识别分类

### 产品图片模型 (ProductImg)
- 关联产品的外键关系
- 产品图片管理

### 荣誉模型 (Award)
- 荣誉描述、荣誉照片
- 公司获奖证书管理

### 文档模型 (Doc)
- 资料名称、文件上传
- 发布时间管理

## 安装和运行

### 环境要求
- Python 3.8+
- Django 5.0.3
- MySQL 5.7+

### 安装步骤

1. **克隆项目**
```bash
git clone [项目地址]
cd hengDaProject
```

2. **创建虚拟环境**
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

3. **安装依赖**
```bash
pip install django
pip install mysqlclient
pip install Pillow
```

4. **配置数据库**
```python
# 在 settings.py 中配置数据库连接
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'testdjnago',
        'USER': 'root',
        'PASSWORD': '123',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

5. **数据库迁移**
```bash
python manage.py makemigrations
python manage.py migrate
```

6. **创建超级用户**
```bash
python manage.py createsuperuser
```

7. **运行开发服务器**
```bash
python manage.py runserver
```

8. **访问网站**
- 前台：http://127.0.0.1:8000/
- 后台管理：http://127.0.0.1:8000/admin/

## 功能特性

### 🎨 响应式设计
- 支持PC端和移动端访问
- Bootstrap框架确保良好的用户体验

### 📝 富文本编辑
- 集成DjangoUeditor编辑器
- 支持图片上传和格式化编辑

### 🖼️ 媒体文件管理
- 自动文件上传和存储
- 图片压缩和优化

### 📊 数据统计
- 新闻和产品浏览量统计
- 用户行为分析

### 🔐 权限管理
- Django Admin后台管理
- 用户权限控制

## 部署说明

### 生产环境配置
1. 修改 `settings.py` 中的 `DEBUG = False`
2. 配置生产环境数据库
3. 设置静态文件收集
4. 配置Web服务器（Nginx + Gunicorn）

### 静态文件收集
```bash
python manage.py collectstatic
```

## 开发团队

- **开发者**：范力维
- **学号**：2240919135
- **项目类型**：Python Web开发课程项目

## 许可证

本项目仅供学习和研究使用。

## 更新日志

### v1.0.0
- 完成基础功能模块开发
- 实现新闻、产品、服务等核心功能
- 集成富文本编辑器
- 完成响应式界面设计

---

如有问题或建议，请联系开发团队。
