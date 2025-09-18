# leave_requests/views.py
from django.shortcuts import render, redirect
from .forms import LeaveRequestForm
from .leave_processor import process_leave_request

def leave_request_view(request):
    if request.method == 'POST':
        form = LeaveRequestForm(request.POST, request.FILES)
        if form.is_valid():
            leave_request = form.save(commit=False)
            leave_request.user = request.user
            
            # --- This is the critical line ---
            process_leave_request(leave_request)
            
            return redirect('some_success_page') # Redirect to a success page or the admin
    else:
        form = LeaveRequestForm()
    return render(request, 'leave_requests/request_form.html', {'form': form})