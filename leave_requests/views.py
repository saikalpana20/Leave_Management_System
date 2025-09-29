# leave_requests/views.py

from django.shortcuts import render, redirect, get_object_or_404
from .forms import LeaveRequestForm
from .leave_processor import process_leave_request
from .models import LeaveRequest
from django.contrib.auth.decorators import login_required

@login_required
def leave_request_view(request):
    if request.method == 'POST':
        form = LeaveRequestForm(request.POST, request.FILES)
        if form.is_valid():
            leave_request = form.save(commit=False)
            leave_request.user = request.user
            
            process_leave_request(leave_request)
            
            return redirect('admin:leave_requests_leaverequest_changelist')
    else:
        form = LeaveRequestForm()
    return render(request, 'leave_requests/request_form.html', {'form': form})

@login_required
def leave_report(request, request_id):
    """
    Displays a detailed report for a single leave request.
    """
    leave_request = get_object_or_404(LeaveRequest, pk=request_id)
    return render(request, 'leave_requests/leave_report.html', {'leave_request': leave_request})