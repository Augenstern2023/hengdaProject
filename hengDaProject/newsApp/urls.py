from django.urls import path
from . import views

app_name = 'newsApp'  # 设置应用名
urlpatterns = [
    path('news/<str:newName>', views.news, name='news'),  # 企业要闻
    path('newDetail/<int:id>/', views.newDetail, name='newDetail'),  # 行业新闻
    # path('notice/', views.notice, name='notice')  # 通知公告
]
