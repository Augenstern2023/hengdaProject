"""
URL configuration for hengDaProject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from homeApp.views import home
from django.conf.urls import include
from django.conf.urls.static import static
from django.conf import settings
# from scienceApp.views import science

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('aboutApp/', include('aboutApp.urls')),  # 添加”公司简介"路由
    path('news/', include('newsApp.urls')),
    path('products/', include('productsApp.urls')),
    path('service/',include('serviceApp.urls')),
    path('contact/',include('contactApp.urls')),
    path('', include('scienceApp.urls')),
    path('ueditor/', include('DjangoUeditor.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

