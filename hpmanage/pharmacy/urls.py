"""
URL configuration for hpmanage project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from pharmacy import views

urlpatterns = [
    path('home/', views.home, name='home'),
    path('add_doctor/', views.add_doctor, name='add_doctor'),
    path('list/', views.list_doctors, name='list_doctors'),
    path('add_patient/', views.add_patient, name='add_patient'),
    path('patient/', views.list_patients, name='list_patients'),
    path('add_doctor/', views.add_doctor, name='add_doctor'),
    path('doctor/', views.list_doctors, name='list_doctors'),
    path('show_doctors/', views.show_doctors, name='show_doctors'),
    path('show_patients/', views.show_patients, name='show_patients'),
    path('dashboard/', views.dashboard, name='dashboard'),

]
