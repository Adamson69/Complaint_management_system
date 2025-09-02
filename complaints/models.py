from django.db import models
from django.conf import settings

# Choices for complaint status
COMPLAINT_STATUS = [
    ("pending", "Pending"),
    ("in_progress", "In Progress"),
    ("resolved", "Resolved"),
    ("rejected", "Rejected"),
]

# Choices for complaint categories
COMPLAINT_CATEGORIES = [
    ("academic", "Academic"),
    ("hostel", "Hostel"),
    ("library", "Library"),
    ("administrative", "Administrative"),
    ("other", "Other"),
]


class Complaint(models.Model):
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="complaints")
    title = models.CharField(max_length=255)
    category = models.CharField(max_length=50, choices=COMPLAINT_CATEGORIES, default="other")
    description = models.TextField()
    status = models.CharField(max_length=20, choices=COMPLAINT_STATUS, default="pending")
    staff = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name="assigned_complaints")
    response = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} ({self.status})"


class Notification(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="notifications")
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Notification for {self.user.username} - {self.message[:30]}..."


# Complaint comments (students, staff, admin can reply)
class ComplaintComment(models.Model):
    complaint = models.ForeignKey(Complaint, on_delete=models.CASCADE, related_name="comments")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comment by {self.user.username} on {self.complaint.title}"
