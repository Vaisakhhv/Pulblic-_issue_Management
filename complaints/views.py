from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import ComplaintForm
from .models import ComplaintGroup
from .models import Complaint
from django.shortcuts import get_object_or_404
from django.db import models

@login_required
def submit_complaint(request):

    if request.method == 'POST':
        form = ComplaintForm(request.POST,request.FILES)

        if form.is_valid():
            complaint = form.save(commit=False)
            complaint.citizen = request.user
            complaint.save()

            # Find an existing group
            group, created = ComplaintGroup.objects.get_or_create(
                category=complaint.category,
                location=complaint.location.strip()
            )
            # Connect complaint to group
            complaint.group = group
            complaint.save()

             # Count total complaints in group
            group.total_reports = group.complaints.count()

            # Automatically calculate priority
            if group.total_reports >= 6:
                group.priority = 'High'

            elif group.total_reports >= 3:
                group.priority = 'Medium'

            else:
                group.priority = 'Low'

            group.save()

  

            return redirect('submit_complaint')

    else:
        form = ComplaintForm()

    return render(request, 'complaints/submit_complaint.html', {
        'form': form
    })
@login_required
def citizen_dashboard(request):

    complaints = Complaint.objects.filter(
        citizen=request.user
    )

    total = complaints.count()

    pending = complaints.filter(
        status='Submitted'
    ).count()

    resolved = complaints.filter(
        status='Resolved'
    ).count()

    return render(request, 'complaints/dashboard.html', {
        'complaints': complaints,
        'total': total,
        'pending': pending,
        'resolved': resolved,
    })


@login_required
def my_complaints(request):

    complaints = Complaint.objects.filter(
        citizen=request.user
    ).order_by('-created_at')

    return render(request, 'complaints/my_complaints.html', {
        'complaints': complaints
    })

@login_required
def track_complaint(request):

    complaints = Complaint.objects.filter(
        citizen=request.user
    ).order_by('-created_at')

    return render(request, 'complaints/track_complaint.html', {
        'complaints': complaints
    })

@login_required
def staff_dashboard(request):

    if not request.user.is_staff:
        return redirect('citizen_dashboard')

    complaints = Complaint.objects.filter(
        department__isnull=False
    ).order_by(
        models.Case(
            models.When(group__priority='High', then=0),
            models.When(group__priority='Medium', then=1),
            models.When(group__priority='Low', then=2),
            default=3,
            output_field=models.IntegerField()
        ),
        '-created_at'
    )

    return render(request, 'complaints/staff_dashboard.html', {
        'complaints': complaints
    })

@login_required
def update_complaint_status(request, complaint_id):

    if not request.user.is_staff:
        return redirect('citizen_dashboard')

    complaint = get_object_or_404(
        Complaint,
        id=complaint_id
    )

    if request.method == 'POST':
        new_status = request.POST.get('status')

        valid_statuses = [
            'Assigned',
            'In Progress',
            'Resolved',
            'Rejected'
        ]

        if new_status in valid_statuses:
            complaint.status = new_status
            complaint.save()


            print("COMPLAINT ID:", complaint.id)
            print("UPDATED STATUS:", complaint.status)

    return redirect('staff_dashboard')