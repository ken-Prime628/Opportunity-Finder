from django.urls import path
from . import views

urlpatterns = [
    # Home and Auth
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Profile Management
    path('complete-profile/', views.complete_profile, name='complete_profile'),
    path('profile/', views.view_profile, name='view_profile'),
    path('profile/<int:user_id>/', views.view_profile, name='view_user_profile'),
    path('edit-profile/', views.edit_profile, name='edit_profile'),
    
    # Job Seeker Specific
    path('dashboard/', views.job_seeker_dashboard, name='dashboard'),
    path('job-seeker/dashboard/', views.job_seeker_dashboard, name='job_seeker_dashboard'),
    
    # Portfolio
    path('portfolio/create/', views.create_portfolio, name='create_portfolio'),
    path('portfolio/auto-generate/', views.auto_generate_portfolio, name='auto_generate_portfolio'),
    path('portfolio/edit/', views.edit_portfolio, name='edit_portfolio'),
    path('portfolio/view/', views.view_portfolio, name='view_portfolio'),
    path('portfolio/<int:job_seeker_id>/', views.view_portfolio, name='view_user_portfolio'),
    path('portfolio/add-samples/', views.add_work_samples, name='add_work_samples'),
    path('work-sample/<int:sample_id>/delete/', views.delete_work_sample, name='delete_work_sample'),
    path('portfolios/explore/', views.explore_portfolios, name='explore_portfolios'),
    
    # Experience & Education
    path('experience/add/', views.add_experience, name='add_experience'),
    path('experience/<int:exp_id>/delete/', views.delete_experience, name='delete_experience'),
    path('education/add/', views.add_education, name='add_education'),
    path('education/<int:edu_id>/delete/', views.delete_education, name='delete_education'),
    
    # Opportunities
    path('opportunities/', views.opportunities_list, name='opportunities'),
    path('ai/discover/', views.ai_discover, name='ai_discover'),
    path('ai/chat/', views.ai_chat, name='ai_chat'),
    path('opportunity/<int:opp_id>/', views.opportunity_detail, name='opportunity_detail'),
    path('opportunity/<int:opp_id>/apply/', views.apply_opportunity, name='apply_opportunity'),
    
    # Applications
    path('applications/', views.my_applications, name='my_applications'),
    path('application/<int:app_id>/', views.application_detail, name='application_detail'),
    path('application/<int:app_id>/withdraw/', views.withdraw_application, name='withdraw_application'),
    path('application/<int:app_id>/status/', views.update_application_status, name='update_application_status'),
    
    # Employer Specific
    path('employer/dashboard/', views.employer_dashboard, name='employer_dashboard'),
    path('opportunity/create/', views.create_opportunity, name='create_opportunity'),
    path('opportunity/<int:opp_id>/edit/', views.edit_opportunity, name='edit_opportunity'),
    path('my-opportunities/', views.my_opportunities, name='my_opportunities'),
    path('opportunity/<int:opp_id>/applications/', views.view_opportunity_applications, name='view_opportunity_applications'),
    
    # Interviews
    path('interviews/', views.my_interviews, name='my_interviews'),
    path('interview/<int:app_id>/schedule/', views.schedule_interview, name='schedule_interview'),
    path('interview/<int:interview_id>/', views.interview_detail, name='interview_detail'),
    path('interview/<int:interview_id>/edit/', views.edit_interview, name='edit_interview'),
    path('interview/<int:interview_id>/feedback/', views.add_interview_feedback, name='add_interview_feedback'),
    
    # AI Recommendations
    path('recommendations/', views.ai_recommendations, name='ai_recommendations'),
    path('recommendation/<int:rec_id>/', views.recommendation_detail, name='recommendation_detail'),
    
    # Notifications
    path('notifications/', views.notifications, name='notifications'),
]
