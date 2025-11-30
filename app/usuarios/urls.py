

from django.contrib import admin
from django.urls import  path

from app.usuarios import views

urlpatterns = [
path('', views.home, name='home'),  # ruta de home
path('inicio/', views.inicio, name='inicio'),   # ruta de inicio 
path('registro/', views.registroUser,name='registroUser'), # la ruta ahora se cre ala funcion en views.py
path('salir/',views.salir, name = 'salir'),

]