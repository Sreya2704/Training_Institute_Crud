from django.db import models

# Create your models here.
class Lead(models.Model):

    STATUS_CHOICES = [
        ('new', 'New'),
        ('contacted', 'Contacted'),
        ('interested', 'Interested'),
        ('not_interested', 'Not Interested'),
        ('joined', 'Joined'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    course = models.CharField(max_length=100)
    qualification = models.CharField(max_length=100)
    source = models.CharField(max_length=100)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    follow_up_date = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)

    # optional industry fields
    assigned_counselor = models.CharField(max_length=100, null=True, blank=True)
    priority = models.CharField(max_length=10, choices=[('hot','Hot'),('warm','Warm'),('cold','Cold')], default='warm')

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

