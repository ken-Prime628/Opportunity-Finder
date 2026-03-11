"""
Portfolio Auto-Generation Module
Automatically generates professional portfolios from user profile data
"""

def generate_portfolio_data(job_seeker):
    """Generate portfolio data from job seeker profile"""
    from .models import Experience, Education, WorkSample
    
    skills_list = []
    if hasattr(job_seeker, 'portfolio') and job_seeker.portfolio:
        skills_list = list(job_seeker.portfolio.skills.values_list('name', flat=True))
    
    portfolio_data = {
        'full_name': job_seeker.user_profile.user.get_full_name() or 'Job Seeker',
        'title': job_seeker.current_title or job_seeker.headline or 'Professional',
        'bio': job_seeker.user_profile.bio or 'Passionate professional seeking new opportunities',
        'email': job_seeker.user_profile.user.email,
        'phone': job_seeker.user_profile.phone or 'Not provided',
        'location': job_seeker.user_profile.location or 'Not specified',
        'profile_picture': job_seeker.user_profile.profile_image or None,
        
        # Experience section
        'experiences': list(Experience.objects.filter(
            job_seeker=job_seeker
        ).order_by('-start_date').values(
            'company', 'job_title', 'description', 'start_date', 'end_date', 'currently_working'
        )),
        
        # Education section
        'educations': list(Education.objects.filter(
            job_seeker=job_seeker
        ).order_by('-start_date').values(
            'school', 'degree', 'field_of_study', 'grade', 'start_date', 'end_date'
        )),
        
        # Skills section
        'skills': skills_list,
        
        # Work samples
        'work_samples': list(WorkSample.objects.filter(
            portfolio__job_seeker=job_seeker
        ).order_by('-created_at')[:6].values(
            'title', 'description', 'image', 'url', 'technologies_used'
        )),
    }
    
    return portfolio_data


def ensure_portfolio(job_seeker):
    """
    Create a simple portfolio card if none exists.
    Returns (portfolio, created: bool)
    """
    from .models import Portfolio
    if hasattr(job_seeker, 'portfolio'):
        return job_seeker.portfolio, False
    
    title = job_seeker.current_title or job_seeker.headline or "Professional Portfolio"
    bio = job_seeker.user_profile.bio or "Passionate professional seeking new opportunities."
    portfolio = Portfolio.objects.create(
        job_seeker=job_seeker,
        title=title,
        summary=bio[:240],
        is_public=True,
    )
    job_seeker.portfolio_submitted = True
    job_seeker.portfolio_public = True
    job_seeker.save(update_fields=['portfolio_submitted', 'portfolio_public'])
    return portfolio, True


def calculate_profile_completion(job_seeker):
    """Calculate profile completion percentage"""
    completion_score = 0
    total_items = 10  # Total checkpoints
    
    # Check basic info
    if job_seeker.user_profile.user.get_full_name():
        completion_score += 1
    if job_seeker.current_title or job_seeker.headline:
        completion_score += 1
    if job_seeker.user_profile.bio and len(job_seeker.user_profile.bio) > 20:
        completion_score += 1
    if job_seeker.user_profile.profile_image:
        completion_score += 1
    if job_seeker.user_profile.phone:
        completion_score += 1
    
    # Check experience
    if job_seeker.experiences.exists():
        completion_score += 1
    
    # Check education
    if job_seeker.education.exists():
        completion_score += 1
    
    from .models import WorkSample
    portfolio = getattr(job_seeker, 'portfolio', None)

    # Check skills via portfolio
    if portfolio and portfolio.skills.exists():
        completion_score += 1
    
    # Check portfolio
    if portfolio:
        completion_score += 1
    
    # Check work samples
    if WorkSample.objects.filter(portfolio__job_seeker=job_seeker).exists():
        completion_score += 1
    
    percentage = int((completion_score / total_items) * 100)
    return {
        'percentage': percentage,
        'items_completed': completion_score,
        'total_items': total_items,
        'status': 'Complete' if percentage == 100 else 'In Progress'
    }


def get_portfolio_recommendations(job_seeker):
    """Get recommendations to complete portfolio"""
    recommendations = []
    from .models import Experience, Education, WorkSample
    
    if not job_seeker.user_profile.user.get_full_name():
        recommendations.append('Add your full name to your profile')
    if not (job_seeker.current_title or job_seeker.headline):
        recommendations.append('Add a professional title')
    if not job_seeker.user_profile.bio or len(job_seeker.user_profile.bio) < 20:
        recommendations.append('Write a compelling bio (at least 20 characters)')
    if not job_seeker.user_profile.profile_image:
        recommendations.append('Add a professional profile picture')
    if not job_seeker.user_profile.phone:
        recommendations.append('Add your contact phone number')
    if not Experience.objects.filter(job_seeker=job_seeker).exists():
        recommendations.append('Add at least one work experience')
    if not Education.objects.filter(job_seeker=job_seeker).exists():
        recommendations.append('Add your education details')
    if not (hasattr(job_seeker, 'portfolio') and job_seeker.portfolio and job_seeker.portfolio.skills.exists()):
        recommendations.append('Add relevant skills to your portfolio')
    if not WorkSample.objects.filter(portfolio__job_seeker=job_seeker).exists():
        recommendations.append('Add work samples to showcase your projects')
    if not hasattr(job_seeker, 'portfolio') or not job_seeker.portfolio:
        recommendations.append('Create a portfolio')
    
    return recommendations
