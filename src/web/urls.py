from django.contrib import admin
from django.urls import path

from web import views

urlpatterns = [
    path("", views.resumo),              # http://127.0.0.1:8000/
    path("admin/", admin.site.urls),     # http://127.0.0.1:8000/admin/
]
