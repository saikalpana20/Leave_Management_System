# leave_requests/urls.py
from django.urls import path
from . import views

urlpatterns = [
path('request/', views.leave_request_view, name='leave_request_view'),    path('report/<int:request_id>/', views.leave_report, name='leave_report'),
]