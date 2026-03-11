from django.contrib import admin
from .models import (
    UserProfile, JobSeekerProfile, EmployerProfile, Portfolio, WorkSample,
    Experience, Education, Opportunity, Application, Interview,
    AIRecommendation, Notification, Skill
)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'user_type', 'location', 'is_profile_complete', 'created_at']
    list_filter = ['user_type', 'is_profile_complete', 'created_at']
    search_fields = ['user__first_name', 'user__last_name', 'user__email']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(JobSeekerProfile)
class JobSeekerProfileAdmin(admin.ModelAdmin):
    list_display = ['user_profile', 'headline', 'experience_level', 'years_of_experience', 'portfolio_submitted']
    list_filter = ['experience_level', 'portfolio_submitted', 'updated_at']
    search_fields = ['user_profile__user__first_name', 'user_profile__user__last_name', 'headline']


@admin.register(EmployerProfile)
class EmployerProfileAdmin(admin.ModelAdmin):
    list_display = ['company_name', 'industry', 'verified', 'updated_at']
    list_filter = ['verified', 'industry', 'updated_at']
    search_fields = ['company_name', 'industry']


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'category']
    list_filter = ['category']
    search_fields = ['name']


@admin.register(Portfolio)
class PortfolioAdmin(admin.ModelAdmin):
    list_display = ['title', 'job_seeker', 'is_public', 'views_count', 'created_at']
    list_filter = ['is_public', 'created_at']
    search_fields = ['title', 'job_seeker__user_profile__user__first_name']
    filter_horizontal = ['skills']


@admin.register(WorkSample)
class WorkSampleAdmin(admin.ModelAdmin):
    list_display = ['title', 'portfolio', 'created_at']
    list_filter = ['created_at']
    search_fields = ['title', 'portfolio__title']


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ['job_title', 'company', 'job_seeker', 'start_date', 'end_date']
    list_filter = ['start_date', 'end_date']
    search_fields = ['job_title', 'company']


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ['school', 'degree', 'field_of_study', 'job_seeker', 'start_date']
    list_filter = ['start_date', 'end_date']
    search_fields = ['school', 'degree', 'field_of_study']


@admin.register(Opportunity)
class OpportunityAdmin(admin.ModelAdmin):
    list_display = ['title', 'employer', 'opportunity_type', 'location', 'is_active', 'posted_date']
    list_filter = ['opportunity_type', 'experience_level', 'is_remote', 'is_active', 'posted_date']
    search_fields = ['title', 'employer__company_name', 'location']
    filter_horizontal = ['required_skills']
    readonly_fields = ['views_count', 'applications_count']


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ['job_seeker', 'opportunity', 'status', 'rating', 'applied_date']
    list_filter = ['status', 'applied_date', 'updated_date']
    search_fields = ['job_seeker__user_profile__user__first_name', 'opportunity__title']
    readonly_fields = ['applied_date', 'updated_date']


@admin.register(Interview)
class InterviewAdmin(admin.ModelAdmin):
    list_display = ['application', 'scheduled_date', 'status', 'interview_type', 'created_by']
    list_filter = ['status', 'scheduled_date', 'interview_type']
    search_fields = ['application__job_seeker__user_profile__user__first_name']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(AIRecommendation)
class AIRecommendationAdmin(admin.ModelAdmin):
    list_display = ['opportunity', 'job_seeker', 'match_score', 'employer_viewed', 'recommendation_date']
    list_filter = ['employer_viewed', 'recommendation_date']
    search_fields = ['opportunity__title', 'job_seeker__user_profile__user__first_name']
    readonly_fields = ['recommendation_date']


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ['recipient', 'notification_type', 'title', 'read', 'created_at']
    list_filter = ['notification_type', 'read', 'created_at']
    search_fields = ['recipient__user__first_name', 'title', 'message']
    readonly_fields = ['created_at']

