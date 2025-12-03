from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),
    path('usuarios/', views.listar_usuarios, name='usuarios'),
    path('register/', views.register, name='register'),
    path('usuarios/nuevo/', views.crear_usuario, name='crear_usuario'),
    path('configuracion/', views.configuracion, name='configuracion'),
    path('eliminar/<int:id>/', views.eliminar_usuario, name='eliminar_usuario'),


]
