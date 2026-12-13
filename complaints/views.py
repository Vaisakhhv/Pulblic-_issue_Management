from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import ComplaintForm


@login_required
def submit_complaint(request):

    if request.method == 'POST':
        form = ComplaintForm(request.POST,request.FILES)

        if form.is_valid():
            complaint = form.save(commit=False)
            complaint.citizen = request.user
            complaint.save()

            return redirect('submit_complaint')

    else:
        form = ComplaintForm()

    return render(request, 'complaints/submit_complaint.html', {
        'form': form
    })