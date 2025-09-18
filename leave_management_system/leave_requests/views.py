# leave_requests/views.py

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import LeaveRequestForm
from .models import LeaveRequest
from .leave_processor import process_leave_request

# The @login_required decorator should be just above the function
@login_required
def submit_leave_request(request):
    if request.method == 'POST':
        form = LeaveRequestForm(request.POST, request.FILES)
        if form.is_valid():
            leave_request = form.save(commit=False)
            leave_request.user = request.user
            leave_request.save()
            
            processed_request = process_leave_request(leave_request)
            
            return redirect('leave_report', request_id=processed_request.id)
    else:
        form = LeaveRequestForm()
    
    return render(request, 'leave_requests/request_form.html', {'form': form})

@login_required
def leave_report(request, request_id):
    leave_request = LeaveRequest.objects.get(id=request_id)
    return render(request, 'leave_requests/report.html', {'leave_request': leave_request})