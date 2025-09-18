from django.shortcuts import render, redirect
from .forms import LeaveRequestForm
from .leave_processor import process_leave_request
from .models import LeaveRequest

def leave_request_view(request):
    if request.method == 'POST':
        form = LeaveRequestForm(request.POST, request.FILES)
        if form.is_valid():
            leave_request = form.save(commit=False)
            leave_request.user = request.user
            
            # This line connects your form submission to the processing logic
            process_leave_request(leave_request)
            
            # Redirect to the admin panel to see the results
            return redirect('admin:leave_requests_leaverequest_changelist')
    else:
        form = LeaveRequestForm()
    return render(request, 'leave_requests/request_form.html', {'form': form})

def leave_report(request, request_id):
    """
    Displays a detailed report for a single leave request.
    """
    leave_request = get_object_or_404(LeaveRequest, pk=request_id)
    return render(request, 'leave_requests/leave_report.html', {'leave_request': leave_request})
