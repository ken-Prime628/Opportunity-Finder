from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import (
    UserProfile, JobSeekerProfile, EmployerProfile, Portfolio, WorkSample,
    Experience, Education, Opportunity, Application, Interview, Skill
)


class UserRegistrationForm(UserCreationForm):
    """Form for new user registration"""
    email = forms.EmailField(
        max_length=254,
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Email Address'
        })
    )
    first_name = forms.CharField(
        max_length=30,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'First Name'
        })
    )
    last_name = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Last Name'
        })
    )
    user_type = forms.ChoiceField(
        choices=[('job_seeker', 'Job Seeker'), ('employer', 'Employer')],
        widget=forms.RadioSelect(attrs={'class': 'form-check-input'})
    )
    password1 = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Password'
        })
    )
    password2 = forms.CharField(
        label='Confirm Password',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirm Password'
        })
    )

    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email', 'user_type', 'password1', 'password2')

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('This email is already registered.')
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.username = self.cleaned_data['email']
        if commit:
            user.save()
        return user


class LoginForm(AuthenticationForm):
    """Custom login form"""
    username = forms.CharField(
        label='Email',
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Email Address'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Password'
        })
    )


class UserProfileForm(forms.ModelForm):
    """Form to update user profile"""
    class Meta:
        model = UserProfile
        fields = ['profile_image', 'bio', 'location', 'phone', 'website', 'linkedin_url', 'github_url']
        widgets = {
            'bio': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'location': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'website': forms.URLInput(attrs={'class': 'form-control'}),
            'linkedin_url': forms.URLInput(attrs={'class': 'form-control'}),
            'github_url': forms.URLInput(attrs={'class': 'form-control'}),
            'profile_image': forms.FileInput(attrs={'class': 'form-control'}),
        }


class JobSeekerProfileForm(forms.ModelForm):
    """Form to complete job seeker profile"""
    class Meta:
        model = JobSeekerProfile
        fields = [
            'headline', 'experience_level', 'years_of_experience', 'current_company',
            'current_title', 'desired_salary_min', 'desired_salary_max',
            'desired_locations', 'relocation_willing'
        ]
        widgets = {
            'headline': forms.TextInput(attrs={'class': 'form-control'}),
            'experience_level': forms.Select(attrs={'class': 'form-select'}),
            'years_of_experience': forms.NumberInput(attrs={'class': 'form-control'}),
            'current_company': forms.TextInput(attrs={'class': 'form-control'}),
            'current_title': forms.TextInput(attrs={'class': 'form-control'}),
            'desired_salary_min': forms.NumberInput(attrs={'class': 'form-control'}),
            'desired_salary_max': forms.NumberInput(attrs={'class': 'form-control'}),
            'desired_locations': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., New York, London, Remote'}),
            'relocation_willing': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class EmployerProfileForm(forms.ModelForm):
    """Form to complete employer profile"""
    class Meta:
        model = EmployerProfile
        fields = ['company_name', 'company_size', 'industry', 'company_website',
                  'company_description', 'headquarters_location', 'founded_year', 'company_logo']
        widgets = {
            'company_name': forms.TextInput(attrs={'class': 'form-control'}),
            'company_size': forms.TextInput(attrs={'class': 'form-control'}),
            'industry': forms.TextInput(attrs={'class': 'form-control'}),
            'company_website': forms.URLInput(attrs={'class': 'form-control'}),
            'company_description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'headquarters_location': forms.TextInput(attrs={'class': 'form-control'}),
            'founded_year': forms.NumberInput(attrs={'class': 'form-control'}),
            'company_logo': forms.FileInput(attrs={'class': 'form-control'}),
        }


class PortfolioForm(forms.ModelForm):
    """Form to create/edit portfolio"""
    skills = forms.ModelMultipleChoiceField(
        queryset=Skill.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False
    )

    class Meta:
        model = Portfolio
        fields = ['title', 'summary', 'skills', 'portfolio_url', 'is_public']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'summary': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
            'portfolio_url': forms.URLInput(attrs={'class': 'form-control'}),
        }


class WorkSampleForm(forms.ModelForm):
    """Form to add work samples to portfolio"""
    class Meta:
        model = WorkSample
        fields = ['title', 'description', 'url', 'image', 'technologies_used']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'url': forms.URLInput(attrs={'class': 'form-control'}),
            'technologies_used': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Python, JavaScript, React'}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
        }


class ExperienceForm(forms.ModelForm):
    """Form to add work experience"""
    class Meta:
        model = Experience
        fields = ['company', 'job_title', 'description', 'start_date', 'end_date', 'currently_working']
        widgets = {
            'company': forms.TextInput(attrs={'class': 'form-control'}),
            'job_title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'end_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'currently_working': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class EducationForm(forms.ModelForm):
    """Form to add education"""
    class Meta:
        model = Education
        fields = ['school', 'degree', 'field_of_study', 'start_date', 'end_date', 'grade', 'description', 'currently_studying']
        widgets = {
            'school': forms.TextInput(attrs={'class': 'form-control'}),
            'degree': forms.TextInput(attrs={'class': 'form-control'}),
            'field_of_study': forms.TextInput(attrs={'class': 'form-control'}),
            'start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'end_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'grade': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'currently_studying': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class OpportunityForm(forms.ModelForm):
    """Form to create/edit opportunities"""
    required_skills = forms.ModelMultipleChoiceField(
        queryset=Skill.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False
    )

    class Meta:
        model = Opportunity
        fields = [
            'title', 'description', 'opportunity_type', 'required_skills',
            'experience_level', 'location', 'is_remote', 'salary_min',
            'salary_max', 'application_deadline'
        ]
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 6}),
            'opportunity_type': forms.Select(attrs={'class': 'form-select'}),
            'experience_level': forms.Select(attrs={'class': 'form-select'}),
            'location': forms.TextInput(attrs={'class': 'form-control'}),
            'salary_min': forms.NumberInput(attrs={'class': 'form-control'}),
            'salary_max': forms.NumberInput(attrs={'class': 'form-control'}),
            'application_deadline': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'is_remote': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class ApplicationForm(forms.ModelForm):
    """Form to apply for opportunities"""
    class Meta:
        model = Application
        fields = ['cover_letter']
        widgets = {
            'cover_letter': forms.Textarea(attrs={'class': 'form-control', 'rows': 6, 'placeholder': 'Tell us why you\'re interested in this opportunity...'}),
        }


class InterviewForm(forms.ModelForm):
    """Form to schedule interviews"""
    class Meta:
        model = Interview
        fields = ['scheduled_date', 'duration_minutes', 'interview_type', 'meeting_link', 'notes']
        widgets = {
            'scheduled_date': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
            'duration_minutes': forms.NumberInput(attrs={'class': 'form-control'}),
            'interview_type': forms.TextInput(attrs={'class': 'form-control'}),
            'meeting_link': forms.URLInput(attrs={'class': 'form-control'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class InterviewFeedbackForm(forms.ModelForm):
    """Form to provide interview feedback"""
    class Meta:
        model = Interview
        fields = ['status', 'feedback']
        widgets = {
            'status': forms.Select(attrs={'class': 'form-select'}),
            'feedback': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }


class ApplicationStatusForm(forms.ModelForm):
    """Form to update application status"""
    class Meta:
        model = Application
        fields = ['status', 'rating', 'notes']
        widgets = {
            'status': forms.Select(attrs={'class': 'form-select'}),
            'rating': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 5}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
