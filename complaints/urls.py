from django.urls import path
from . import views

app_name = 'complaints'

urlpatterns = [
    # Student URLs
    path('student/dashboard/', views.student_dashboard, name='student_dashboard'),
    path('student/file-complaint/', views.file_complaint, name='file_complaint'),
    path('student/my-complaints/', views.my_complaints, name='my_complaints'),
    path("register/student/", views.register_student, name="register_student"),

    # Staff URLs
    path("register/staff/", views.register_staff, name="register_staff"),
    path('staff/dashboard/', views.staff_dashboard, name='staff_dashboard'),
    path('staff/complaints/', views.staff_complaints, name='staff_complaints'),
    path('staff/assigned/', views.assigned_complaints, name='assigned_complaints'),
    path('staff/reports/', views.staff_reports, name='staff_reports'),
    path('staff/resolve/<int:complaint_id>/', views.staff_resolve_complaint, name='staff_resolve_complaint'),
    path('staff/respond/<int:complaint_id>/', views.respond_complaint, name='respond_complaint'),

    # Admin URLs
    path('admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin/user-management/', views.user_management, name='user_management'),
    path('admin/all-complaints/', views.all_complaints, name='all_complaints'),
    path('admin/reports/', views.admin_reports, name='admin_reports'),
    path('admin/assign/<int:complaint_id>/', views.assign_complaint, name='assign_complaint'),

    # Common URLs
    path('complaint/<int:complaint_id>/', views.complaint_detail, name='complaint_detail'),
    path('mark-notification-read/<int:notification_id>/', views.mark_notification_read, name='mark_notification_read'),
]
