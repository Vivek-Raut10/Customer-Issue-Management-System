
from django.db import models
from django.contrib.auth.models import User

class ComplaintSource(models.Model):
    name = models.CharField(max_length=50, unique=True)
    def __str__(self):
        return self.name

class Complaint(models.Model):
    STATUS=[
        ('OPEN','Open'),
        ('IN_PROGRESS','In Progress'),
        ('RESOLVED','Resolved'),
        ('CLOSED','Closed')
    ]

    customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='complaints')
    source = models.ForeignKey(ComplaintSource, on_delete=models.SET_NULL, null=True)
    assigned_to = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_complaints'
    )

    title = models.CharField(max_length=200)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS, default='OPEN')
    created_at = models.DateTimeField(auto_now_add=True)
