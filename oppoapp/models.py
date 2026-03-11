from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone

# User Type Choices
USER_TYPE_CHOICES = [
    ('job_seeker', 'Job Seeker'),
    ('employer', 'Employer'),
]

EXPERIENCE_LEVEL_CHOICES = [
    ('entry', 'Entry Level'),
    ('mid', 'Mid Level'),
    ('senior', 'Senior'),
    ('executive', 'Executive'),
]

OPPORTUNITY_TYPE_CHOICES = [
    ('job', 'Full-Time Job'),
    ('internship', 'Internship'),
    ('scholarship', 'Scholarship'),
    ('fellowship', 'Fellowship'),
    ('part_time', 'Part-Time'),
    ('contract', 'Contract'),
]

APPLICATION_STATUS_CHOICES = [
    ('submitted', 'Submitted'),
    ('reviewing', 'Under Review'),
    ('shortlisted', 'Shortlisted'),
    ('interview_scheduled', 'Interview Scheduled'),
    ('rejected', 'Rejected'),
    ('accepted', 'Accepted'),
    ('withdrawn', 'Withdrawn'),
]

INTERVIEW_STATUS_CHOICES = [
    ('scheduled', 'Scheduled'),
    ('completed', 'Completed'),
    ('cancelled', 'Cancelled'),
    ('no_show', 'No Show'),
]


class UserProfile(models.Model):
    """Extended user profile for authentication and user type"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    user_type = models.CharField(max_length=20, choices=USER_TYPE_CHOICES)
    profile_image = models.ImageField(upload_to='profile_images/', null=True, blank=True)
    bio = models.TextField(blank=True, null=True, max_length=500)
    location = models.CharField(max_length=255, blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    website = models.URLField(blank=True, null=True)
    linkedin_url = models.URLField(blank=True, null=True)
    github_url = models.URLField(blank=True, null=True)
    is_profile_complete = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.get_full_name()} ({self.get_user_type_display()})"


class JobSeekerProfile(models.Model):
    """Detailed profile for job seekers"""
    user_profile = models.OneToOneField(UserProfile, on_delete=models.CASCADE, related_name='job_seeker')
    headline = models.CharField(max_length=255, blank=True)
    experience_level = models.CharField(max_length=20, choices=EXPERIENCE_LEVEL_CHOICES, default='entry')
    years_of_experience = models.IntegerField(default=0, validators=[MinValueValidator(0)])
    current_company = models.CharField(max_length=255, blank=True, null=True)
    current_title = models.CharField(max_length=255, blank=True, null=True)
    desired_salary_min = models.IntegerField(blank=True, null=True, validators=[MinValueValidator(0)])
    desired_salary_max = models.IntegerField(blank=True, null=True, validators=[MinValueValidator(0)])
    desired_locations = models.CharField(max_length=500, blank=True, help_text="Comma-separated list")
    relocation_willing = models.BooleanField(default=False)
    portfolio_submitted = models.BooleanField(default=False)
    portfolio_public = models.BooleanField(default=False)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user_profile.user.get_full_name()} - Job Seeker Profile"


class EmployerProfile(models.Model):
    """Detailed profile for employers"""
    user_profile = models.OneToOneField(UserProfile, on_delete=models.CASCADE, related_name='employer')
    company_name = models.CharField(max_length=255)
    company_size = models.CharField(max_length=100, blank=True)
    industry = models.CharField(max_length=255, blank=True)
    company_website = models.URLField(blank=True, null=True)
    company_description = models.TextField(blank=True)
    headquarters_location = models.CharField(max_length=255, blank=True)
    founded_year = models.IntegerField(blank=True, null=True)
    company_logo = models.ImageField(upload_to='company_logos/', blank=True, null=True)
    verified = models.BooleanField(default=False)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.company_name} - Employer Profile"


class Skill(models.Model):
    """Skills that can be added to portfolios"""
    name = models.CharField(max_length=100, unique=True)
    category = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Portfolio(models.Model):
    """Portfolio for job seekers"""
    job_seeker = models.OneToOneField(JobSeekerProfile, on_delete=models.CASCADE, related_name='portfolio')
    title = models.CharField(max_length=255)
    summary = models.TextField()
    skills = models.ManyToManyField(Skill, blank=True)
    portfolio_url = models.URLField(blank=True, null=True)
    is_public = models.BooleanField(default=True)
    views_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.job_seeker.user_profile.user.get_full_name()} - {self.title}"


class WorkSample(models.Model):
    """Work samples/projects for portfolios"""
    portfolio = models.ForeignKey(Portfolio, on_delete=models.CASCADE, related_name='work_samples')
    title = models.CharField(max_length=255)
    description = models.TextField()
    url = models.URLField(blank=True, null=True)
    image = models.ImageField(upload_to='work_samples/', blank=True, null=True)
    technologies_used = models.CharField(max_length=500, blank=True, help_text="Comma-separated")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Experience(models.Model):
    """Work experience for job seeker profiles"""
    job_seeker = models.ForeignKey(JobSeekerProfile, on_delete=models.CASCADE, related_name='experiences')
    company = models.CharField(max_length=255)
    job_title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    currently_working = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-start_date']

    def __str__(self):
        return f"{self.job_title} at {self.company}"


class Education(models.Model):
    """Education background for job seekers"""
    job_seeker = models.ForeignKey(JobSeekerProfile, on_delete=models.CASCADE, related_name='education')
    school = models.CharField(max_length=255)
    degree = models.CharField(max_length=255)
    field_of_study = models.CharField(max_length=255)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    grade = models.CharField(max_length=10, blank=True)
    description = models.TextField(blank=True)
    currently_studying = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-start_date']

    def __str__(self):
        return f"{self.degree} from {self.school}"


class Opportunity(models.Model):
    """Job opportunities, internships, scholarships, fellowships"""
    employer = models.ForeignKey(EmployerProfile, on_delete=models.CASCADE, related_name='opportunities')
    title = models.CharField(max_length=255)
    description = models.TextField()
    opportunity_type = models.CharField(max_length=50, choices=OPPORTUNITY_TYPE_CHOICES)
    required_skills = models.ManyToManyField(Skill, blank=True)
    experience_level = models.CharField(max_length=20, choices=EXPERIENCE_LEVEL_CHOICES)
    location = models.CharField(max_length=255)
    is_remote = models.BooleanField(default=False)
    salary_min = models.IntegerField(blank=True, null=True)
    salary_max = models.IntegerField(blank=True, null=True)
    salary_currency = models.CharField(max_length=3, default='USD')
    application_deadline = models.DateField()
    posted_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    views_count = models.IntegerField(default=0)
    applications_count = models.IntegerField(default=0)

    class Meta:
        ordering = ['-posted_date']

    def __str__(self):
        return f"{self.title} at {self.employer.company_name}"


class Application(models.Model):
    """Job applications from job seekers"""
    job_seeker = models.ForeignKey(JobSeekerProfile, on_delete=models.CASCADE, related_name='applications')
    opportunity = models.ForeignKey(Opportunity, on_delete=models.CASCADE, related_name='applications')
    status = models.CharField(max_length=50, choices=APPLICATION_STATUS_CHOICES, default='submitted')
    cover_letter = models.TextField(blank=True, null=True)
    applied_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)
    rating = models.IntegerField(blank=True, null=True, validators=[MinValueValidator(1), MaxValueValidator(5)])
    notes = models.TextField(blank=True, null=True)

    class Meta:
        ordering = ['-applied_date']
        unique_together = ('job_seeker', 'opportunity')

    def __str__(self):
        return f"{self.job_seeker.user_profile.user.get_full_name()} - {self.opportunity.title}"


class Interview(models.Model):
    """Interview scheduling"""
    application = models.OneToOneField(Application, on_delete=models.CASCADE, related_name='interview')
    scheduled_date = models.DateTimeField()
    duration_minutes = models.IntegerField(default=60)
    interview_type = models.CharField(max_length=100, default='Video Call')
    meeting_link = models.URLField(blank=True, null=True)
    status = models.CharField(max_length=50, choices=INTERVIEW_STATUS_CHOICES, default='scheduled')
    notes = models.TextField(blank=True, null=True)
    feedback = models.TextField(blank=True, null=True)
    created_by = models.ForeignKey(EmployerProfile, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Interview - {self.application}"


class AIRecommendation(models.Model):
    """AI-driven recommendations for employers"""
    opportunity = models.ForeignKey(Opportunity, on_delete=models.CASCADE, related_name='ai_recommendations')
    job_seeker = models.ForeignKey(JobSeekerProfile, on_delete=models.CASCADE, related_name='ai_recommendations')
    match_score = models.FloatField(validators=[MinValueValidator(0), MaxValueValidator(100)])
    reason = models.TextField()
    recommendation_date = models.DateTimeField(auto_now_add=True)
    employer_viewed = models.BooleanField(default=False)

    class Meta:
        ordering = ['-match_score']
        unique_together = ('opportunity', 'job_seeker')

    def __str__(self):
        return f"Match: {self.job_seeker.user_profile.user.get_full_name()} - {self.opportunity.title}"


class Notification(models.Model):
    """Notifications for users"""
    NOTIFICATION_TYPES = [
        ('application', 'New Application'),
        ('interview', 'Interview Scheduled'),
        ('message', 'New Message'),
        ('opportunity', 'New Opportunity'),
        ('recommendation', 'AI Recommendation'),
        ('status_change', 'Application Status Changed'),
    ]
    
    recipient = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='notifications')
    notification_type = models.CharField(max_length=50, choices=NOTIFICATION_TYPES)
    title = models.CharField(max_length=255)
    message = models.TextField()
    read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    related_url = models.URLField(blank=True, null=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} - {self.recipient.user.get_full_name()}"
