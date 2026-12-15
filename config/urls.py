from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from users.views import CustomLoginView


urlpatterns = [

    # Homepage - Automatic Citizen/Staff Login
    path('', CustomLoginView.as_view(), name='home'),

    # Admin
    path('admin/', admin.site.urls),

    # User Registration, Login and Logout
    path('users/', include('users.urls')),

    # Complaint Management
    path('complaints/', include('complaints.urls')),

]

# Media files
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )