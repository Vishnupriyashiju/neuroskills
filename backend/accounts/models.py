from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ('ADMIN', 'Admin'),
        ('CONTRIBUTOR', 'Contributor'),
        ('PARENT', 'Parent'),
        ('CHILD', 'Child'),
    )

    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
from django.conf import settings

class ChildProfile(models.Model):
    parent = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='children'
    )
    child_user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='child_profile'
    )
    age = models.IntegerField()
    diagnosis = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.child_user.username
class ParentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username
class ChildProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    parent = models.ForeignKey(ParentProfile, on_delete=models.CASCADE, related_name="children")

    age = models.IntegerField()
    mood = models.CharField(max_length=20, blank=True)
    sensory_mode = models.CharField(
        max_length=20,
        choices=[
            ('LOW', 'Low Stimulation'),
            ('MEDIUM', 'Medium Stimulation'),
            ('HIGH', 'High Stimulation')
        ],
        default='MEDIUM'
    )

    def __str__(self):
        return self.user.username
class ContributorProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    is_approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username


