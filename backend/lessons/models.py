from django.db import models
from django.conf import settings

class Lesson(models.Model):

    LESSON_TYPE_CHOICES = (
        ('TEXT', 'Text'),
        ('PDF', 'PDF'),
        ('VIDEO', 'Video Link'),
        ('AUDIO', 'Audio'),
        ('IMAGE', 'Image / Visual'),
        ('STORY', 'Social Story'),
    )

    STATUS_CHOICES = (
        ('PENDING', 'Pending Approval'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
    )

    title = models.CharField(max_length=200)
    lesson_type = models.CharField(max_length=20, choices=LESSON_TYPE_CHOICES)
    content = models.TextField(blank=True, null=True)

    uploaded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='lessons'
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='PENDING'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
