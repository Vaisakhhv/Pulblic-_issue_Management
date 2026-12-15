from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView
from django.urls import reverse

def register(request):

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = UserCreationForm()

    return render(request, 'users/register.html', {'form': form})
class CustomLoginView(LoginView):

    template_name = 'users/login.html'

    def get_success_url(self):

        if self.request.user.is_staff:
            return reverse('staff_dashboard')

        return reverse('citizen_dashboard')