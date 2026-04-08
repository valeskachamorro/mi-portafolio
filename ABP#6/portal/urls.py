from django.urls import path
from .views import inicio,Contactanos
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('',inicio, name='inicio'),
    path('contacto/',Contactanos,name='contactanos'),
    path('resultado-contacto/', views.resultado_contacto, name='resultado_contacto'),
    path('login/',auth_views.LoginView.as_view(template_name='login.html'),name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('somos/', views.somos, name='somos'),
    path('contabilidad/', views.contabilidad, name='contabilidad'),
    path('condominios/', views.condominios, name='condominios'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('asesoria/', views.asesorias, name='asesoria'),
    path('acceso/', views.acceso, name='acceso'),

]