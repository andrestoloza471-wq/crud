from django.urls import path 
from . import views 

urlpatterns = [
    path('', views.lista_libros, name='lista_libros'),
    path('libro/<int:pk>/', views.detalle_libro, name='detalle_libro'),
    path('libro/nuevo/', views.crear_libro, name='crear_libro'),
    path ('libro/<int:pk>/editar/', views.editar_libro, name='editar_libro'),
    path('libro/<int:pk>/eliminar/', views.eliminar_libro, name='eliminar_libro'),
]