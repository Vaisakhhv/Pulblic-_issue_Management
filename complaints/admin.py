from django.contrib import admin
from .models import Category,Complaint


# Register your models here.
admin.site.register(Category)

@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'citizen',
        'category',
        'location',
        'status',
        'created_at'
    )
    list_filter = ('status', 'category')

    search_fields = ('title', 'location', 'description')

