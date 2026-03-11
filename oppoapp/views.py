from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q, Count, Avg
from django.http import JsonResponse, HttpResponseForbidden
from django.views.decorators.http import require_http_methods
from django.utils import timezone
from datetime import timedelta
from django.core.paginator import Paginator

from .models import (
    UserProfile, JobSeekerProfile, EmployerProfile, Portfolio, 
    Opportunity, Application, Interview, Skill, Notification,
    Experience, Education, WorkSample, AIRecommendation
)
from .forms import (
    UserRegistrationForm, LoginForm, UserProfileForm, JobSeekerProfileForm,
    EmployerProfileForm, PortfolioForm, WorkSampleForm, ExperienceForm,
    EducationForm, OpportunityForm, ApplicationForm, InterviewForm,
    InterviewFeedbackForm, ApplicationStatusForm
)
from .portfolio_generator import (
    generate_portfolio_data, calculate_profile_completion, 
    get_portfolio_recommendations, ensure_portfolio
)
from .external_sources import harvest_external
from django.core.paginator import Paginator
from django.views.decorators.csrf import csrf_exempt
from django.utils.text import Truncator


# ============================================================================
# AUTHENTICATION VIEWS
# ============================================================================

def home(request):
    """Home page"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    featured_opportunities = Opportunity.objects.filter(is_active=True).count()
    total_companies = EmployerProfile.objects.filter(verified=True).count()
    total_seekers = JobSeekerProfile.objects.filter(portfolio_submitted=True).count()
    
    context = {
        'featured_opportunities': featured_opportunities,
        'total_companies': total_companies,
        'total_seekers': total_seekers,
    }
    return render(request, 'home.html', context)


def register(request):
    """Register new user"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            user_type = form.cleaned_data['user_type']
            
            # Create or update user profile (signals may have created a shell profile)
            user_profile, _ = UserProfile.objects.update_or_create(
                user=user,
                defaults={'user_type': user_type}
            )
            
            # Ensure specific profile exists based on user type
            if user_type == 'job_seeker':
                JobSeekerProfile.objects.get_or_create(user_profile=user_profile)
            else:
                EmployerProfile.objects.get_or_create(user_profile=user_profile)
            
            # Redirect to login page
            messages.success(request, 'Account created successfully! Please log in.')
            return redirect('login')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'auth/register.html', {'form': form})


def login_view(request):
    """Login user"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name}!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid email or password.')
    else:
        form = LoginForm()
    
    return render(request, 'auth/login.html', {'form': form})


def logout_view(request):
    """Logout user"""
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('home')


# ============================================================================
# PROFILE VIEWS
# ============================================================================

@login_required(login_url='login')
def complete_profile(request):
    """Complete user profile after registration"""
    # Check if user has profile
    if not hasattr(request.user, 'profile') or request.user.profile is None:
        messages.error(request, 'Profile not found. Please register again.')
        return redirect('register')
    
    user_profile = request.user.profile
    
    if request.method == 'POST':
        user_form = UserProfileForm(request.POST, request.FILES, instance=user_profile)
        
        if user_profile.user_type == 'job_seeker':
            job_seeker = user_profile.job_seeker
            seeker_form = JobSeekerProfileForm(request.POST, instance=job_seeker)
            
            if user_form.is_valid() and seeker_form.is_valid():
                user_form.save()
                seeker_form.save()
                user_profile.is_profile_complete = True
                user_profile.save()
                ensure_portfolio(job_seeker)
                messages.success(request, 'Profile completed successfully!')
                return redirect('job_seeker_dashboard')
            context = {'user_form': user_form, 'specific_form': seeker_form, 'user_type': 'job_seeker'}
        else:
            employer = user_profile.employer
            employer_form = EmployerProfileForm(request.POST, request.FILES, instance=employer)
            
            if user_form.is_valid() and employer_form.is_valid():
                user_form.save()
                employer_form.save()
                user_profile.is_profile_complete = True
                user_profile.save()
                messages.success(request, 'Profile completed successfully!')
                return redirect('employer_dashboard')
            context = {'user_form': user_form, 'specific_form': employer_form, 'user_type': 'employer'}
        
        return render(request, 'profile/complete_profile.html', context)
    else:
        user_form = UserProfileForm(instance=user_profile)
        
        if user_profile.user_type == 'job_seeker':
            specific_form = JobSeekerProfileForm(instance=user_profile.job_seeker)
            context = {'user_form': user_form, 'specific_form': specific_form, 'user_type': 'job_seeker'}
        else:
            specific_form = EmployerProfileForm(instance=user_profile.employer)
            context = {'user_form': user_form, 'specific_form': specific_form, 'user_type': 'employer'}
        
        return render(request, 'profile/complete_profile.html', context)


@login_required(login_url='login')
def view_profile(request, user_id=None):
    """View user profile"""
    if user_id:
        user = get_object_or_404(User, id=user_id)
    else:
        user = request.user
    
    # Check if user profile exists
    if not hasattr(user, 'profile') or user.profile is None:
        messages.error(request, 'User profile not found.')
        return redirect('home')
    
    user_profile = user.profile
    context = {'user_profile': user_profile}
    
    if user_profile.user_type == 'job_seeker':
        context['job_seeker'] = user_profile.job_seeker
        if hasattr(user_profile.job_seeker, 'portfolio'):
            context['portfolio'] = user_profile.job_seeker.portfolio
    else:
        context['employer'] = user_profile.employer
        context['opportunities_count'] = Opportunity.objects.filter(employer=user_profile.employer).count()
    
    return render(request, 'profile/view_profile.html', context)


@login_required(login_url='login')
def edit_profile(request):
    """Edit user profile"""
    # Check if user has profile
    if not hasattr(request.user, 'profile') or request.user.profile is None:
        messages.warning(request, 'Please complete your profile first.')
        return redirect('complete_profile')
    
    user_profile = request.user.profile
    
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=user_profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('view_profile')
    else:
        form = UserProfileForm(instance=user_profile)
    
    return render(request, 'profile/edit_profile.html', {'form': form})


# ============================================================================
# JOB SEEKER VIEWS - PORTFOLIO
# ============================================================================

@login_required(login_url='login')
def job_seeker_dashboard(request):
    """Job seeker dashboard"""
    # Check if user has profile
    if not hasattr(request.user, 'profile') or request.user.profile is None:
        messages.warning(request, 'Please complete your profile first.')
        return redirect('complete_profile')
    
    if request.user.profile.user_type != 'job_seeker':
        return HttpResponseForbidden()
    
    job_seeker = request.user.profile.job_seeker
    applications = job_seeker.applications.all()
    
    # Portfolio completion
    portfolio_completion = calculate_profile_completion(job_seeker)
    portfolio_recommendations = get_portfolio_recommendations(job_seeker)
    
    # Statistics
    total_applications = applications.count()
    shortlisted = applications.filter(status='shortlisted').count()
    accepted = applications.filter(status='accepted').count()
    rejected = applications.filter(status='rejected').count()
    
    # Recent notifications
    notifications = request.user.profile.notifications.all()[:5]
    
    context = {
        'job_seeker': job_seeker,
        'applications': applications[:5],
        'total_applications': total_applications,
        'shortlisted': shortlisted,
        'accepted': accepted,
        'rejected': rejected,
        'notifications': notifications,
        'portfolio_completion': portfolio_completion,
        'portfolio_recommendations': portfolio_recommendations,
    }
    return render(request, 'dashboard/job_seeker_dashboard.html', context)


@login_required(login_url='login')
def create_portfolio(request):
    """Create job seeker portfolio"""
    if request.user.profile.user_type != 'job_seeker':
        return HttpResponseForbidden()
    
    job_seeker = request.user.profile.job_seeker
    
    # Check if portfolio already exists
    if hasattr(job_seeker, 'portfolio'):
        return redirect('edit_portfolio')
    
    if request.method == 'POST':
        form = PortfolioForm(request.POST)
        if form.is_valid():
            portfolio = form.save(commit=False)
            portfolio.job_seeker = job_seeker
            portfolio.save()
            form.save_m2m()
            
            job_seeker.portfolio_submitted = True
            job_seeker.portfolio_public = form.cleaned_data.get('is_public', True)
            job_seeker.save()
            
            messages.success(request, 'Portfolio created successfully!')
            return redirect('add_work_samples')
    else:
        form = PortfolioForm()
    
    return render(request, 'portfolio/create_portfolio.html', {'form': form})


@login_required(login_url='login')
def auto_generate_portfolio(request):
    """Auto-generate a simple portfolio card from existing profile data"""
    if request.user.profile.user_type != 'job_seeker':
        return HttpResponseForbidden()
    
    job_seeker = request.user.profile.job_seeker
    
    # If already has a portfolio, don't duplicate
    if hasattr(job_seeker, 'portfolio'):
        messages.info(request, 'Portfolio already exists. You can edit it anytime.')
        return redirect('view_portfolio')
    
    title = job_seeker.current_title or job_seeker.headline or "Professional Portfolio"
    summary = job_seeker.user_profile.bio or "Passionate professional seeking new opportunities."
    summary = Truncator(summary).chars(240)
    
    portfolio = Portfolio.objects.create(
        job_seeker=job_seeker,
        title=title,
        summary=summary,
        portfolio_url=None,
        is_public=True,
    )
    
    job_seeker.portfolio_submitted = True
    job_seeker.portfolio_public = True
    job_seeker.save(update_fields=['portfolio_submitted', 'portfolio_public'])
    
    messages.success(request, 'Portfolio generated automatically. You can add work samples or edit details now.')
    return redirect('view_portfolio')


@login_required(login_url='login')
def edit_portfolio(request):
    """Edit portfolio"""
    # Check if user has a profile
    if not hasattr(request.user, 'profile') or request.user.profile is None:
        messages.warning(request, 'Please complete your profile first.')
        return redirect('complete_profile')
    
    if request.user.profile.user_type != 'job_seeker':
        return HttpResponseForbidden()
    
    # Try to get portfolio
    try:
        portfolio = Portfolio.objects.get(job_seeker=request.user.profile.job_seeker)
    except Portfolio.DoesNotExist:
        messages.info(request, 'You haven\'t created a portfolio yet. Create one first!')
        return redirect('create_portfolio')
    
    if request.method == 'POST':
        form = PortfolioForm(request.POST, instance=portfolio)
        if form.is_valid():
            form.save()
            messages.success(request, 'Portfolio updated successfully!')
            return redirect('view_portfolio')
    else:
        form = PortfolioForm(instance=portfolio)
    
    return render(request, 'portfolio/edit_portfolio.html', {'form': form})


@login_required(login_url='login')
def view_portfolio(request, job_seeker_id=None):
    """View portfolio"""
    # Check if user has a profile
    if not hasattr(request.user, 'profile') or request.user.profile is None:
        messages.warning(request, 'Please complete your profile first.')
        return redirect('complete_profile')
    
    if job_seeker_id:
        job_seeker = get_object_or_404(JobSeekerProfile, id=job_seeker_id)
    else:
        # Check if user is a job seeker
        if request.user.profile.user_type != 'job_seeker':
            messages.error(request, 'Only job seekers can have portfolios.')
            return redirect('home')
        
        job_seeker = request.user.profile.job_seeker
    
    # Try to get portfolio, redirect to create if it doesn't exist
    try:
        portfolio = Portfolio.objects.get(job_seeker=job_seeker)
    except Portfolio.DoesNotExist:
        # If viewing own portfolio, offer to create one
        if not job_seeker_id and request.user.profile.user_type == 'job_seeker':
            messages.info(request, 'You haven\'t created a portfolio yet. Create one now!')
            return redirect('create_portfolio')
        else:
            # If viewing someone else's portfolio, show 404
            messages.error(request, 'This user does not have a portfolio yet.')
            return redirect('home')
    
    work_samples = portfolio.work_samples.all()
    
    # Split technologies for each work sample
    for sample in work_samples:
        if sample.technologies_used:
            sample.tech_list = [tech.strip() for tech in sample.technologies_used.split(',')]
        else:
            sample.tech_list = []
    
    # Increment views
    portfolio.views_count += 1
    portfolio.save()
    
    context = {
        'portfolio': portfolio,
        'work_samples': work_samples,
        'job_seeker': job_seeker,
    }
    return render(request, 'portfolio/view_portfolio.html', context)


@login_required(login_url='login')
def add_work_samples(request):
    """Add work samples to portfolio"""
    # Check if user has a profile
    if not hasattr(request.user, 'profile') or request.user.profile is None:
        messages.warning(request, 'Please complete your profile first.')
        return redirect('complete_profile')
    
    if request.user.profile.user_type != 'job_seeker':
        return HttpResponseForbidden()
    
    # Try to get portfolio
    try:
        portfolio = Portfolio.objects.get(job_seeker=request.user.profile.job_seeker)
    except Portfolio.DoesNotExist:
        messages.info(request, 'You need to create a portfolio first!')
        return redirect('create_portfolio')
    
    if request.method == 'POST':
        form = WorkSampleForm(request.POST, request.FILES)
        if form.is_valid():
            work_sample = form.save(commit=False)
            work_sample.portfolio = portfolio
            work_sample.save()
            messages.success(request, 'Work sample added successfully!')
            return redirect('add_work_samples')
    else:
        form = WorkSampleForm()
    
    work_samples = portfolio.work_samples.all()
    
    # Split technologies for each work sample
    for sample in work_samples:
        if sample.technologies_used:
            sample.tech_list = [tech.strip() for tech in sample.technologies_used.split(',')]
        else:
            sample.tech_list = []
    
    context = {'form': form, 'work_samples': work_samples, 'portfolio': portfolio}
    return render(request, 'portfolio/add_work_samples.html', context)


@login_required(login_url='login')
def delete_work_sample(request, sample_id):
    """Delete work sample"""
    work_sample = get_object_or_404(WorkSample, id=sample_id)
    portfolio = work_sample.portfolio
    
    if portfolio.job_seeker.user_profile.user != request.user:
        return HttpResponseForbidden()
    
    work_sample.delete()
    messages.success(request, 'Work sample deleted.')
    return redirect('add_work_samples')


# ============================================================================
# JOB SEEKER VIEWS - EXPERIENCE & EDUCATION
# ============================================================================

@login_required(login_url='login')
def add_experience(request):
    """Add work experience"""
    if request.user.profile.user_type != 'job_seeker':
        return HttpResponseForbidden()
    
    job_seeker = request.user.profile.job_seeker
    
    if request.method == 'POST':
        form = ExperienceForm(request.POST)
        if form.is_valid():
            experience = form.save(commit=False)
            experience.job_seeker = job_seeker
            experience.save()
            messages.success(request, 'Experience added successfully!')
            return redirect('add_experience')
    else:
        form = ExperienceForm()
    
    experiences = job_seeker.experiences.all()
    context = {'form': form, 'experiences': experiences}
    return render(request, 'profile/add_experience.html', context)


@login_required(login_url='login')
def delete_experience(request, exp_id):
    """Delete experience"""
    experience = get_object_or_404(Experience, id=exp_id)
    
    if experience.job_seeker.user_profile.user != request.user:
        return HttpResponseForbidden()
    
    experience.delete()
    messages.success(request, 'Experience deleted.')
    return redirect('add_experience')


@login_required(login_url='login')
def add_education(request):
    """Add education"""
    if request.user.profile.user_type != 'job_seeker':
        return HttpResponseForbidden()
    
    job_seeker = request.user.profile.job_seeker
    
    if request.method == 'POST':
        form = EducationForm(request.POST)
        if form.is_valid():
            education = form.save(commit=False)
            education.job_seeker = job_seeker
            education.save()
            messages.success(request, 'Education added successfully!')
            return redirect('add_education')
    else:
        form = EducationForm()
    
    educations = job_seeker.education.all()
    context = {'form': form, 'educations': educations}
    return render(request, 'profile/add_education.html', context)


@login_required(login_url='login')
def delete_education(request, edu_id):
    """Delete education"""
    education = get_object_or_404(Education, id=edu_id)
    
    if education.job_seeker.user_profile.user != request.user:
        return HttpResponseForbidden()
    
    education.delete()
    messages.success(request, 'Education deleted.')
    return redirect('add_education')


# ============================================================================
# OPPORTUNITIES VIEWS
# ============================================================================

@login_required(login_url='login')
def opportunities_list(request):
    """Browse internal + external opportunities with search and recommendations."""
    qs = Opportunity.objects.filter(is_active=True)

    q = request.GET.get('q', '').strip()
    category = request.GET.get('category', '').strip()
    location = request.GET.get('location', '').strip()
    level = request.GET.get('level', '').strip()
    remote_only = request.GET.get('remote')

    if category:
        qs = qs.filter(opportunity_type=category)
    if level:
        qs = qs.filter(experience_level=level)
    if remote_only:
        qs = qs.filter(is_remote=True)
    if q:
        qs = qs.filter(
            Q(title__icontains=q) |
            Q(description__icontains=q) |
            Q(employer__company_name__icontains=q)
        )
    if location:
        qs = qs.filter(location__icontains=location)

    qs = qs.order_by('-posted_date')
    paginator = Paginator(qs, 12)
    page_obj = paginator.get_page(request.GET.get('page', 1))

    external_opps = harvest_external(search=q or None, category=category or None, location=location or None, limit=50)
    recommended = external_opps[:4] if external_opps else []
    external_opps = external_opps[:24]

    context = {
        'page_obj': page_obj,
        'external_opps': external_opps,
        'recommended': recommended,
        'q': q,
        'category': category,
        'location': location,
        'experience_level': level,
        'remote_only': remote_only,
        'categories': Opportunity._meta.get_field('opportunity_type').choices,
    }
    return render(request, 'opportunities/opportunities_list.html', context)


# ============================================================================
# AI DISCOVERY (OpportunityAI)
# ============================================================================

def _score_opportunity_for_profile(opp, profile):
    score = 0
    skills = profile.get('skills', [])
    interests = profile.get('interests', [])
    country = (profile.get('country') or '').lower()
    level = (profile.get('education_level') or '').lower()

    # skill / interest match
    for s in skills:
        if s in opp.get('skills', []):
            score += 2
    for i in interests:
        if i in opp.get('interests', []):
            score += 2

    # location
    loc = (opp.get('location') or '').lower()
    if country and (country in loc or loc in ['remote', 'global']):
        score += 1

    # education level
    opp_level = (opp.get('education_level') or 'any').lower()
    if opp_level in ['any', level]:
        score += 1
    return score


@login_required(login_url='login')
def ai_discover(request):
    profile_data = {}
    recommendations = []
    external = []

    if request.method == 'POST':
        profile_data = {
            'age': request.POST.get('age', '').strip(),
            'country': request.POST.get('country', '').strip(),
            'education_level': request.POST.get('education_level', '').strip().lower(),
            'skills': [s.strip().lower() for s in request.POST.get('skills', '').split(',') if s.strip()],
            'interests': [i.strip().lower() for i in request.POST.get('interests', '').split(',') if i.strip()],
        }

        # internal opportunities mapped to dict for scoring
        internal = []
        for opp in Opportunity.objects.filter(is_active=True).select_related('employer')[:200]:
            internal.append({
                'title': opp.title,
                'organization': opp.employer.company_name,
                'location': opp.location or ('Remote' if opp.is_remote else ''),
                'category': opp.opportunity_type,
                'deadline': opp.application_deadline,
                'education_level': 'any',
                'skills': [s.name.lower() for s in opp.required_skills.all()],
                'interests': [],
                'application_link': request.build_absolute_uri(reverse('opportunity_detail', args=[opp.id])),
                'description': opp.description[:220],
            })

        external = harvest_external(
            search=profile_data.get('interests', [''])[0] if profile_data.get('interests') else None,
            category=None,
            location=profile_data.get('country'),
            limit=30,
        )

        combined = internal + external
        scored = []
        for opp in combined:
            s = _score_opportunity_for_profile(opp, profile_data)
            scored.append((s, opp))
        scored.sort(key=lambda x: x[0], reverse=True)
        recommendations = [o for s, o in scored if s > 0][:9] or [o for s, o in scored[:9]]

    context = {
        'profile': profile_data,
        'recommendations': recommendations,
        'external': external[:12],
    }
    return render(request, 'ai/discover.html', context)


@csrf_exempt
@login_required(login_url='login')
def ai_chat(request):
    if request.method != 'POST':
        return JsonResponse({'reply': 'Please POST a message.'}, status=400)
    data = json.loads(request.body.decode('utf-8'))
    msg = (data.get('message') or '').lower()
    reply = "Tell me your skills, interests, and country so I can suggest scholarships or internships."
    if 'scholar' in msg:
        reply = "Try global scholarships like the Global Youth Scholarship and Women in STEM Grant."
    elif 'intern' in msg or 'internship' in msg:
        reply = "Consider remote tech internships; the AI Research Internship is a great start."
    elif 'hackathon' in msg or 'competition' in msg:
        reply = "Join the Global Hackathon Series to build fast and compete."
    elif 'grant' in msg:
        reply = "Look at innovation grants such as Women in STEM Grant or civic tech fellowships."
    return JsonResponse({'reply': reply})

@login_required(login_url='login')
def opportunity_detail(request, opp_id):
    """View opportunity detail"""
    opportunity = get_object_or_404(Opportunity, id=opp_id)
    
    # Increment views
    opportunity.views_count += 1
    opportunity.save()
    
    # Check if user has applied
    user_application = None
    if request.user.profile.user_type == 'job_seeker':
        user_application = Application.objects.filter(
            opportunity=opportunity,
            job_seeker=request.user.profile.job_seeker
        ).first()
    
    context = {
        'opportunity': opportunity,
        'user_application': user_application,
    }
    return render(request, 'opportunities/opportunity_detail.html', context)


@login_required(login_url='login')
def apply_opportunity(request, opp_id):
    """Apply for an opportunity"""
    if request.user.profile.user_type != 'job_seeker':
        return HttpResponseForbidden()
    
    opportunity = get_object_or_404(Opportunity, id=opp_id)
    job_seeker = request.user.profile.job_seeker
    
    # Check if already applied
    if Application.objects.filter(job_seeker=job_seeker, opportunity=opportunity).exists():
        messages.warning(request, 'You have already applied for this opportunity.')
        return redirect('opportunity_detail', opp_id=opp_id)
    
    if request.method == 'POST':
        form = ApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.job_seeker = job_seeker
            application.opportunity = opportunity
            application.save()
            
            # Increment applications count
            opportunity.applications_count += 1
            opportunity.save()
            
            messages.success(request, 'Application submitted successfully!')
            return redirect('job_seeker_dashboard')
    else:
        form = ApplicationForm()
    
    context = {'form': form, 'opportunity': opportunity}
    return render(request, 'opportunities/apply.html', context)


# ============================================================================
# APPLICATIONS VIEWS
# ============================================================================

@login_required(login_url='login')
def my_applications(request):
    """View job seeker's applications"""
    if request.user.profile.user_type != 'job_seeker':
        return HttpResponseForbidden()
    
    job_seeker = request.user.profile.job_seeker
    applications = job_seeker.applications.all()
    
    # Filter
    status = request.GET.get('status')
    if status:
        applications = applications.filter(status=status)
    
    context = {
        'applications': applications,
        'status': status,
    }
    return render(request, 'applications/my_applications.html', context)


@login_required(login_url='login')
def application_detail(request, app_id):
    """View application detail"""
    application = get_object_or_404(Application, id=app_id)
    
    # Check permissions
    if request.user.profile.user_type == 'job_seeker':
        if application.job_seeker.user_profile.user != request.user:
            return HttpResponseForbidden()
    elif request.user.profile.user_type == 'employer':
        if application.opportunity.employer.user_profile.user != request.user:
            return HttpResponseForbidden()
    
    context = {'application': application}
    return render(request, 'applications/application_detail.html', context)


@login_required(login_url='login')
def withdraw_application(request, app_id):
    """Withdraw application"""
    application = get_object_or_404(Application, id=app_id)
    
    if application.job_seeker.user_profile.user != request.user:
        return HttpResponseForbidden()
    
    if request.method == 'POST':
        application.status = 'withdrawn'
        application.save()
        messages.success(request, 'Application withdrawn.')
        return redirect('my_applications')
    
    return render(request, 'applications/confirm_withdraw.html', {'application': application})


# ============================================================================
# EMPLOYER VIEWS
# ============================================================================

@login_required(login_url='login')
def employer_dashboard(request):
    """Employer dashboard"""
    # Check if user has profile
    if not hasattr(request.user, 'profile') or request.user.profile is None:
        messages.warning(request, 'Please complete your profile first.')
        return redirect('complete_profile')
    
    if request.user.profile.user_type != 'employer':
        return HttpResponseForbidden()
    
    employer = request.user.profile.employer
    opportunities = employer.opportunities.all()
    
    # Statistics
    total_opportunities = opportunities.count()
    total_applications = Application.objects.filter(opportunity__employer=employer).count()
    shortlisted = Application.objects.filter(opportunity__employer=employer, status='shortlisted').count()
    interviews_scheduled = Interview.objects.filter(created_by=employer).count()
    
    # Recent applications
    recent_applications = Application.objects.filter(
        opportunity__employer=employer
    ).order_by('-applied_date')[:5]
    
    # Notifications
    notifications = request.user.profile.notifications.all()[:5]
    
    context = {
        'employer': employer,
        'opportunities': opportunities,
        'total_opportunities': total_opportunities,
        'total_applications': total_applications,
        'shortlisted': shortlisted,
        'interviews_scheduled': interviews_scheduled,
        'recent_applications': recent_applications,
        'notifications': notifications,
    }
    return render(request, 'dashboard/employer_dashboard.html', context)


@login_required(login_url='login')
def create_opportunity(request):
    """Create job opportunity"""
    if request.user.profile.user_type != 'employer':
        return HttpResponseForbidden()
    
    if request.method == 'POST':
        form = OpportunityForm(request.POST)
        if form.is_valid():
            opportunity = form.save(commit=False)
            opportunity.employer = request.user.profile.employer
            opportunity.save()
            form.save_m2m()
            messages.success(request, 'Opportunity created successfully!')
            return redirect('opportunity_detail', opp_id=opportunity.id)
    else:
        form = OpportunityForm()
    
    return render(request, 'opportunities/create_opportunity.html', {'form': form})


@login_required(login_url='login')
def edit_opportunity(request, opp_id):
    """Edit opportunity"""
    opportunity = get_object_or_404(Opportunity, id=opp_id)
    
    if opportunity.employer.user_profile.user != request.user:
        return HttpResponseForbidden()
    
    if request.method == 'POST':
        form = OpportunityForm(request.POST, instance=opportunity)
        if form.is_valid():
            form.save()
            messages.success(request, 'Opportunity updated successfully!')
            return redirect('view_opportunity_applications', opp_id=opp_id)
    else:
        form = OpportunityForm(instance=opportunity)
    
    return render(request, 'opportunities/edit_opportunity.html', {'form': form, 'opportunity': opportunity})


@login_required(login_url='login')
def my_opportunities(request):
    """View employer's opportunities"""
    if request.user.profile.user_type != 'employer':
        return HttpResponseForbidden()
    
    opportunities = request.user.profile.employer.opportunities.all()
    
    context = {'opportunities': opportunities}
    return render(request, 'opportunities/my_opportunities.html', context)


@login_required(login_url='login')
def view_opportunity_applications(request, opp_id):
    """View applications for an opportunity"""
    opportunity = get_object_or_404(Opportunity, id=opp_id)
    
    if opportunity.employer.user_profile.user != request.user:
        return HttpResponseForbidden()
    
    applications = opportunity.applications.all()
    
    # Filter by status
    status = request.GET.get('status')
    if status:
        applications = applications.filter(status=status)
    
    context = {
        'opportunity': opportunity,
        'applications': applications,
        'status': status,
    }
    return render(request, 'opportunities/opportunity_applications.html', context)


# ============================================================================
# INTERVIEW VIEWS
# ============================================================================

@login_required(login_url='login')
def schedule_interview(request, app_id):
    """Schedule interview"""
    application = get_object_or_404(Application, id=app_id)
    
    if application.opportunity.employer.user_profile.user != request.user:
        return HttpResponseForbidden()
    
    # Check if interview already exists
    if hasattr(application, 'interview'):
        return redirect('edit_interview', interview_id=application.interview.id)
    
    if request.method == 'POST':
        form = InterviewForm(request.POST)
        if form.is_valid():
            interview = form.save(commit=False)
            interview.application = application
            interview.created_by = application.opportunity.employer
            interview.save()
            
            # Update application status
            application.status = 'shortlisted'
            application.save()
            
            messages.success(request, 'Interview scheduled successfully!')
            return redirect('interview_detail', interview_id=interview.id)
    else:
        form = InterviewForm()
    
    context = {'form': form, 'application': application}
    return render(request, 'interviews/schedule_interview.html', context)


@login_required(login_url='login')
def edit_interview(request, interview_id):
    """Edit interview"""
    interview = get_object_or_404(Interview, id=interview_id)
    
    if interview.created_by.user_profile.user != request.user:
        return HttpResponseForbidden()
    
    if request.method == 'POST':
        form = InterviewForm(request.POST, instance=interview)
        if form.is_valid():
            form.save()
            messages.success(request, 'Interview updated successfully!')
            return redirect('interview_detail', interview_id=interview.id)
    else:
        form = InterviewForm(instance=interview)
    
    return render(request, 'interviews/edit_interview.html', {'form': form, 'interview': interview})


@login_required(login_url='login')
def interview_detail(request, interview_id):
    """View interview detail"""
    interview = get_object_or_404(Interview, id=interview_id)
    
    # Check permissions
    if request.user.profile.user_type == 'job_seeker':
        if interview.application.job_seeker.user_profile.user != request.user:
            return HttpResponseForbidden()
    elif request.user.profile.user_type == 'employer':
        if interview.created_by.user_profile.user != request.user:
            return HttpResponseForbidden()
    
    context = {'interview': interview}
    return render(request, 'interviews/interview_detail.html', context)


@login_required(login_url='login')
def add_interview_feedback(request, interview_id):
    """Add feedback to interview"""
    interview = get_object_or_404(Interview, id=interview_id)
    
    if interview.created_by.user_profile.user != request.user:
        return HttpResponseForbidden()
    
    if request.method == 'POST':
        form = InterviewFeedbackForm(request.POST, instance=interview)
        if form.is_valid():
            form.save()
            messages.success(request, 'Interview feedback saved!')
            return redirect('interview_detail', interview_id=interview.id)
    else:
        form = InterviewFeedbackForm(instance=interview)
    
    context = {'form': form, 'interview': interview}
    return render(request, 'interviews/add_feedback.html', context)


@login_required(login_url='login')
def my_interviews(request):
    """View scheduled interviews"""
    if request.user.profile.user_type == 'employer':
        interviews = Interview.objects.filter(created_by=request.user.profile.employer)
    else:
        interviews = Interview.objects.filter(application__job_seeker=request.user.profile.job_seeker)
    
    status = request.GET.get('status')
    if status:
        interviews = interviews.filter(status=status)

    events = [
        {
            "title": interview.application.opportunity.title,
            "start": interview.scheduled_date.isoformat(),
            "url": reverse('interview_detail', args=[interview.id]),
        }
        for interview in interviews
    ]

    context = {
        'interviews': interviews,
        'status': status,
        'events': events,
    }
    return render(request, 'interviews/my_interviews.html', context)


# ============================================================================
# AI RECOMMENDATIONS (EMPLOYER)
# ============================================================================

@login_required(login_url='login')
def ai_recommendations(request):
    """View AI recommendations for employer"""
    if request.user.profile.user_type != 'employer':
        return HttpResponseForbidden()
    
    employer = request.user.profile.employer
    
    # Get recommendations for all employer's opportunities
    recommendations = AIRecommendation.objects.filter(
        opportunity__employer=employer
    ).select_related('job_seeker', 'opportunity').order_by('-match_score')
    
    # Filter by opportunity
    opp_id = request.GET.get('opportunity')
    if opp_id:
        recommendations = recommendations.filter(opportunity_id=opp_id)
    
    context = {
        'recommendations': recommendations,
        'employer_opportunities': employer.opportunities.all(),
        'selected_opportunity': opp_id,
    }
    return render(request, 'recommendations/ai_recommendations.html', context)


@login_required(login_url='login')
def recommendation_detail(request, rec_id):
    """View recommendation detail"""
    recommendation = get_object_or_404(AIRecommendation, id=rec_id)
    
    if recommendation.opportunity.employer.user_profile.user != request.user:
        return HttpResponseForbidden()
    
    # Mark as viewed
    recommendation.employer_viewed = True
    recommendation.save()
    
    context = {'recommendation': recommendation}
    return render(request, 'recommendations/recommendation_detail.html', context)


# ============================================================================
# UPDATE APPLICATION STATUS (EMPLOYER)
# ============================================================================

@login_required(login_url='login')
def update_application_status(request, app_id):
    """Update application status"""
    application = get_object_or_404(Application, id=app_id)
    
    if application.opportunity.employer.user_profile.user != request.user:
        return HttpResponseForbidden()
    
    if request.method == 'POST':
        form = ApplicationStatusForm(request.POST, instance=application)
        if form.is_valid():
            form.save()
            messages.success(request, 'Application status updated!')
            return redirect('application_detail', app_id=app_id)
    else:
        form = ApplicationStatusForm(instance=application)
    
    context = {'form': form, 'application': application}
    return render(request, 'applications/update_status.html', context)


# ============================================================================
# NOTIFICATIONS
# ============================================================================

@login_required(login_url='login')
def notifications(request):
    """View user notifications"""
    user_notifications = request.user.profile.notifications.all()
    
    # Mark as read
    unread = user_notifications.filter(read=False)
    unread.update(read=True)
    
    context = {'notifications': user_notifications}
    return render(request, 'notifications.html', context)


# ============================================================================
# SEARCH & EXPLORE
# ============================================================================

@login_required(login_url='login')
def explore_portfolios(request):
    """Explore job seeker portfolios (for employers)"""
    if request.user.profile.user_type != 'employer':
        return HttpResponseForbidden()
    
    portfolios = Portfolio.objects.filter(is_public=True)
    
    # Search
    search = request.GET.get('search')
    if search:
        portfolios = portfolios.filter(
            Q(title__icontains=search) |
            Q(summary__icontains=search) |
            Q(job_seeker__user_profile__user__first_name__icontains=search) |
            Q(job_seeker__user_profile__user__last_name__icontains=search)
        )
    
    # Filter by skill
    skill = request.GET.get('skill')
    if skill:
        portfolios = portfolios.filter(skills__name=skill)
    
    portfolios = portfolios.order_by('-views_count')
    
    context = {
        'portfolios': portfolios,
        'search': search,
        'skill': skill,
        'all_skills': Skill.objects.all(),
    }
    return render(request, 'portfolio/explore_portfolios.html', context)

