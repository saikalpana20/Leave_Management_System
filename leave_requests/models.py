from django.db import models
from django.contrib.auth.models import User

class LeaveRequest(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    reason_text = models.TextField()
    start_date = models.DateField()
    end_date = models.DateField()
    num_days = models.IntegerField()
    document = models.FileField(upload_to='leave_documents/', null=True, blank=True)
    
    # Fields that will be set dynamically
    category = models.CharField(max_length=50, null=True, blank=True)
    confidence_score = models.FloatField(null=True, blank=True)
    sentiment_score = models.FloatField(null=True, blank=True)
    attendance_impact = models.TextField(null=True, blank=True)

    # Document validation status with specific choices
    VALIDATION_CHOICES = (
        ('Pending', 'Pending Review'),
        ('Validated', 'Validated'),
        ('Invalid', 'Invalid'),
    )
    document_validation_status = models.CharField(
        max_length=20,
        choices=VALIDATION_CHOICES,
        default='Pending',
        verbose_name="Document Validation Status"
    )
    
    created_at = models.DateTimeField(auto_now_add=True)

    # Status field for approval process
    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    )
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Pending')

    def __str__(self):
        return f"Leave request by {self.user.username} - {self.status}"
