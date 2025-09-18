# leave_requests/admin.py
from django.contrib import admin
from .models import LeaveRequest

@admin.register(LeaveRequest)
class LeaveRequestAdmin(admin.ModelAdmin):
    list_display = (
        'user', 'start_date', 'end_date', 'status', 'category', 'confidence_score'
    )
    list_filter = ('status', 'category')
    search_fields = ('user__username', 'reason_text')
    actions = ['approve_requests', 'reject_requests']

    def approve_requests(self, request, queryset):
        queryset.update(status='Approved')
        self.message_user(request, "Selected leave requests have been approved.")

    approve_requests.short_description = "Approve selected leave requests"

def reject_requests(self, request, queryset):
        queryset.update(status='Rejected')
        self.message_user(request, "Selected leave requests have been rejected.")

reject_requests.short_description = "Reject selected leave requests"