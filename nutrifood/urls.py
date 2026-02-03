"""
URL configuration for nutrifood project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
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
from django.urls import path, include
from counter import views as counter_views  


urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include('counter.urls')),
    path('', counter_views.home, name='home'),
    path('login/', counter_views.login_view, name='login'),
    path('register/', counter_views.register_view, name='register'),
    path('logout/', counter_views.logout_view, name='logout'),
]
