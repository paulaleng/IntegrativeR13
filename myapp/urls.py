from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),   # 👈 this fixes the root URL
    path('add/', views.add_record),
    path('view/', views.show_records),
]
