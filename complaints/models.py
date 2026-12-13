from django.db import models

# Create your models here.

class Category(models.Model):
    name=models.CharField(max_length=100)
    description=models.TextField(blank=True)

    def __str__(self):
        return self.name

class Complaint(models.Model):

    STATUS_CHOICES = [
        ('Submitted', 'Submitted'),
        ('Assigned', 'Assigned'),
        ('In Progress', 'In Progress'),
        ('Resolved', 'Resolved'),
        ('Rejected', 'Rejected'),
    ]

    citizen = models.ForeignKey(
        'auth.User',
        on_delete=models.CASCADE
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=255)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Submitted'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
         ordering = ['-created_at']

    def __str__(self):
        return self.title
    
    image = models.ImageField(
    upload_to='complaint_images/',
    blank=True,
    null=True
)