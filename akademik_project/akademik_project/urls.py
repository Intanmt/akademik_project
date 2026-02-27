"""
URL configuration for akademik_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from mahasiswa.views import index as mahasiswa
from beranda.views import index as beranda
from dosen.views import index as dosen
from mata_kuliah.views import index as mata_kuliah

urlpatterns = [
    path('admin/', admin.site.urls),
    path('mahasiswa/', mahasiswa),
    path('beranda/', beranda),
    path('dosen/', dosen),
    path('mata_kuliah/', mata_kuliah),
]