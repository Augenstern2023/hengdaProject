from django.urls import path
from . import views

app_name = 'contactApp'  # 设置应用名
urlpatterns = [
    path('recruit/', views.recruit, name='recruit'),  # 企业要闻
    path('contact/', views.contact, name='contact')  # 行业新闻
]
