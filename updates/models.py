from django.db import models
from django.contrib.auth.models import User

class FieldUpdate(models.Model):
    CATEGORY_CHOICES = [
        ('pest_alert', 'Pest Alert'),
        ('weather', 'Weather Observation'),
        ('crop_condition', 'Crop Condition'),
        ('fertilizer', 'Fertilizer Tip'),
        ('general', 'General Insight'),
    ]

    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='updates')
    timestamp = models.DateTimeField(auto_now_add=True)
    title = models.CharField(max_length=200)
    message = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    image = models.ImageField(upload_to='updates/', blank=True, null=True)

    class Meta:
        ordering = ['-timestamp']

    def __str__(self):
        return f"{self.title} by {self.author.username}"
