from django.contrib import admin
from .models import Category,Complaint,ComplaintGroup,Department
from django.db.models import Case, When, IntegerField

# Register your models here.
admin.site.register(Category)

@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'citizen',
        'category',
        'department',
        'location',
        'status',
        'created_at'
    )
    list_filter = ('status', 'category',  'department')

    search_fields = ('title', 'location', 'description')

@admin.register(ComplaintGroup)
class ComplaintGroupAdmin(admin.ModelAdmin):

    list_display = (
        'location',
        'category',
        'total_reports',
        'priority',
        'created_at'
    )

    list_filter = ('priority', 'category')

    search_fields = ('location',)

    def get_queryset(self, request):

        queryset = super().get_queryset(request)

        return queryset.annotate(
          priority_order=Case(
            When(priority='High', then=0),
            When(priority='Medium', then=1),
            When(priority='Low', then=2),
            output_field=IntegerField()
        )
    ).order_by('priority_order')

admin.site.register(Department)