from django.urls import path
from . import views

urlpatterns = [
    path('submit/', views.submit_complaint, name='submit_complaint'),
    path('dashboard/', views.citizen_dashboard, name='citizen_dashboard'),
    path('my-complaints/', views.my_complaints, name='my_complaints'),
    path('track-complaint/', views.track_complaint, name='track_complaint'),
    path('staff-dashboard/', views.staff_dashboard, name='staff_dashboard'),
    path(
    'update-status/<int:complaint_id>/',
    views.update_complaint_status,
    name='update_complaint_status'
    ),
]