"""
Django signals for Opportunity Finder application.
These handle automatic model creation and updates.
"""

from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import UserProfile, JobSeekerProfile, EmployerProfile


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """
    Create a UserProfile automatically when a new User is created.
    This ensures every user has a profile.
    """
    if created:
        # Only create if it doesn't already exist
        if not hasattr(instance, 'profile'):
            UserProfile.objects.get_or_create(user=instance)


@receiver(post_save, sender=UserProfile)
def create_specific_profile(sender, instance, created, **kwargs):
    """
    Create JobSeekerProfile or EmployerProfile when UserProfile is created.
    """
    if created:
        if instance.user_type == 'job_seeker':
            JobSeekerProfile.objects.get_or_create(user_profile=instance)
        elif instance.user_type == 'employer':
            EmployerProfile.objects.get_or_create(user_profile=instance)


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    """
    Save UserProfile when User is saved.
    """
    if hasattr(instance, 'profile'):
        instance.profile.save()
