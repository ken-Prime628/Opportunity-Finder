"""
Django management command to create missing user profiles.
Usage: python manage.py fix_missing_profiles
"""

from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from oppoapp.models import UserProfile, JobSeekerProfile, EmployerProfile


class Command(BaseCommand):
    help = 'Create missing user profiles for existing users'

    def handle(self, *args, **options):
        """Handle the command execution"""
        users_without_profile = []
        profiles_created = 0

        # Find all users without profiles
        all_users = User.objects.all()
        for user in all_users:
            if not hasattr(user, 'profile') or user.profile is None:
                users_without_profile.append(user)

        if not users_without_profile:
            self.stdout.write(
                self.style.SUCCESS('✓ All users have profiles!')
            )
            return

        self.stdout.write(
            self.style.WARNING(
                f'Found {len(users_without_profile)} user(s) without profiles.'
            )
        )

        # Create profiles for users without them
        for user in users_without_profile:
            try:
                # Default to job_seeker if user_type is not specified
                profile, created = UserProfile.objects.get_or_create(
                    user=user,
                    defaults={'user_type': 'job_seeker'}
                )
                
                if created:
                    # Create the specific profile
                    if profile.user_type == 'job_seeker':
                        JobSeekerProfile.objects.get_or_create(user_profile=profile)
                    elif profile.user_type == 'employer':
                        EmployerProfile.objects.get_or_create(user_profile=profile)
                    
                    profiles_created += 1
                    self.stdout.write(
                        self.style.SUCCESS(
                            f'✓ Created profile for user: {user.username} ({profile.user_type})'
                        )
                    )
            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(
                        f'✗ Error creating profile for {user.username}: {str(e)}'
                    )
                )

        self.stdout.write(
            self.style.SUCCESS(
                f'\n✓ Successfully created {profiles_created} profile(s)!'
            )
        )
