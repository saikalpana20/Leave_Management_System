# leave_requests/forms.py
from django import forms
from .models import LeaveRequest

class LeaveRequestForm(forms.ModelForm):
    class Meta:
        model = LeaveRequest
        fields = [
            'reason_text', 'start_date', 'end_date', 'num_days', 'document'
        ]
        labels = {
            'reason_text': 'Reason for leave',
            'num_days': 'No. of days',
        }
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
        }