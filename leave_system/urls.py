# leave_system/urls.py

from django.contrib import admin
from django.urls import path, include
from django.views.generic.base import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('leave/', include('leave_requests.urls')),
    path('accounts/', include('django.contrib.auth.urls')), # New: Authentication URLs
    path('', RedirectView.as_view(url='/leave/request/', permanent=True)),
]