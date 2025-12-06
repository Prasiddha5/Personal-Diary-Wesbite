"""
URL configuration for DIARY project.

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
from diary_app import views
from django.contrib.auth import views as auth_views
urlpatterns = [
    path('admin/', admin.site.urls),
    path("", views.index, name="index"),
    path("entry_list", views.entry_list, name="entry_list"),
    path("entry_create/", views.entry_create, name="entry_create"),
    path("entry_detail/<int:pk>/", views.entry_detail, name="entry_detail"),
    path("entry_delete/<int:pk>/", views.entry_delete, name="entry_delete"),
    path("entry_update/<int:pk>/", views.entry_update, name="entry_update"),
    path("accounts/login/", auth_views.LoginView.as_view(), name="login"),
    path("accounts/logout/", auth_views.LogoutView.as_view(), name="logout"),

]
