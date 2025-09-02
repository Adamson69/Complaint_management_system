from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('student/register/', views.student_register, name='student_register'),
    path('staff/register/', views.staff_register, name='staff_register'),
    path('admin/register/', views.admin_register, name='admin_register'),
    path('student/login/', views.student_login, name='student_login'),
    path('staff/login/', views.staff_login, name='staff_login'),
    path('admin/login/', views.admin_login, name='admin_login'),
    path('logout/', views.user_logout, name='logout'),
    path('dashboard/', views.redirect_dashboard, name='redirect_dashboard'),
]
