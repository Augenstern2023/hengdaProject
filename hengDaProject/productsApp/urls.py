from django.urls import path

from productsApp.views import products, productDetail


# from . import views

app_name = 'productsApp'  # 设置应用名

urlpatterns = [
    path('products/<str:productName>', products, name='products'),  # 新的路由
    path('productDetail/<int:id>/', productDetail, name='productDetail'),
]
