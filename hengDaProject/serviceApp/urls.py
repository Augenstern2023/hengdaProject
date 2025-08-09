from django.urls import path
from . import views

app_name = 'serviceApp'  # 设置应用名
urlpatterns = [
    path('download/', views.download, name='download'),  # 资料下载页面
    path('getDoc/<int:id>/', views.getDoc, name='getDoc'),  # 单项资料下载
    path('platform/', views.platform, name='platform'),
]
