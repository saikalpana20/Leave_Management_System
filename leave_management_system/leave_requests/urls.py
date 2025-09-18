# leave_requests/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('request/', views.submit_leave_request, name='submit_leave_request'),
    path('report/<int:request_id>/', views.leave_report, name='leave_report'),
]