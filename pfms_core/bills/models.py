from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Bill(models.Model):
    CATEGORY_CHOICES = [
        ('Electricity', 'Electricity'),
        ('Mobile Recharge', 'Mobile Recharge'),
        ('DishTV', 'DishTV'),
        ('Internet', 'Internet'),
        ('Water', 'Water'),
        ('Rent', 'Rent'),
        ('Other', 'Other'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    due_date = models.DateField()
    is_paid = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.category})"

    def is_upcoming(self):
        """Returns True if due in next 24 hours"""
        return (self.due_date - timezone.now().date()).days == 1
