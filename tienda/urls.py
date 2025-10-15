from django.urls import path
from . import views

urlpatterns = [
    
    path('', views.lista_productos, name='lista_productos'),
    path('producto/<int:id>/', views.detalle_producto, name='detalle_producto'),
    path('categoria/<int:categoria_id>/', views.producto_por_categoria, name='producto_por_categoria'),
]