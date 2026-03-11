# Opportunity Finder - Complete Django Web Application

## 🌍 Project Overview

**Opportunity Finder** is a comprehensive, production-ready Django web application that connects job seekers with employers globally. The platform enables:

- **Job Seekers**: Register, build professional portfolios, apply for opportunities, track applications, and schedule interviews
- **Employers**: Post opportunities globally, review AI-matched candidates, schedule interviews, and manage recruitment
- **Global Opportunities**: Jobs, internships, scholarships, and fellowships from companies worldwide
- **AI-Powered Matching**: Intelligent recommendation system for employers to find best-fit candidates

---

## 🎯 Key Features

### For Job Seekers
✅ User registration and authentication
✅ Complete professional profile with bio, location, LinkedIn/GitHub
✅ Portfolio creation and management
✅ Work samples/projects showcase
✅ Experience and education tracking
✅ Browse and apply for global opportunities
✅ Application status tracking
✅ Interview scheduling and notifications
✅ Dashboard with statistics
✅ Explore employer portfolios (for employers)

### For Employers
✅ Company registration and verification
✅ Post opportunities (jobs, internships, scholarships, fellowships)
✅ AI-powered candidate recommendations
✅ Application management and filtering
✅ Interview scheduling system
✅ Candidate portfolio exploration
✅ Applicant ratings and notes
✅ Dashboard with comprehensive analytics
✅ Interview feedback system

### General Features
✅ Clean, professional, responsive UI design
✅ Real-time notifications
✅ User type segregation (job seeker vs employer)
✅ Secure authentication
✅ Image uploads (profiles, portfolios, company logos)
✅ Search and filtering
✅ Mobile-responsive design
✅ Dark-mode ready CSS

---

## 🛠️ Technology Stack

### Backend
- **Django 6.0.3** - Web framework
- **Python 3.8+** - Programming language
- **SQLite** (development) / **PostgreSQL** (production)
- **Django ORM** - Database ORM

### Frontend
- **Bootstrap 5.3** - CSS framework
- **HTML5** - Markup
- **CSS3** - Styling
- **JavaScript (Vanilla)** - Dynamic interactions
- **Font Awesome 6.4** - Icons

### Development Tools
- **Git** - Version control
- **Django Admin** - Database management

---

## 📁 Project Structure

```
Opportunity_Finder/
├── manage.py                          # Django management script
├── db.sqlite3                         # Development database
├── requirements.txt                   # Python dependencies
│
├── Opportunity_Finder/                # Main project settings
│   ├── settings.py                   # Django settings
│   ├── urls.py                       # Main URL routing
│   ├── wsgi.py                       # WSGI configuration
│   └── asgi.py                       # ASGI configuration
│
├── oppoapp/                          # Main Django app
│   ├── models.py                     # Database models
│   ├── views.py                      # View functions
│   ├── forms.py                      # Django forms
│   ├── urls.py                       # App URL routing
│   ├── admin.py                      # Django admin
│   └── migrations/                   # Database migrations
│
├── templates/                         # HTML templates
│   ├── base.html                     # Master template
│   ├── home.html                     # Home page
│   ├── auth/                         # Authentication templates
│   │   ├── register.html
│   │   └── login.html
│   ├── profile/                      # Profile templates
│   │   ├── complete_profile.html
│   │   ├── view_profile.html
│   │   ├── edit_profile.html
│   │   ├── add_experience.html
│   │   └── add_education.html
│   ├── dashboard/                    # Dashboard templates
│   │   ├── job_seeker_dashboard.html
│   │   └── employer_dashboard.html
│   ├── portfolio/                    # Portfolio templates
│   ├── opportunities/                # Opportunity templates
│   ├── applications/                 # Application templates
│   ├── interviews/                   # Interview templates
│   ├── recommendations/              # AI recommendation templates
│   └── notifications.html
│
├── static/                           # Static files
│   ├── css/
│   │   └── style.css                # Custom CSS
│   └── js/
│       └── main.js                  # Custom JavaScript
│
└── media/                            # User uploads (created at runtime)
    ├── profile_images/
    ├── company_logos/
    └── work_samples/
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (venv or virtualenv)

### Installation Steps

#### 1. **Create and Activate Virtual Environment**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python -m venv venv
source venv/bin/activate
```

#### 2. **Install Dependencies**
```bash
pip install Django==6.0.3 Pillow
```

#### 3. **Create requirements.txt** (for future reference)
```bash
pip freeze > requirements.txt
```

#### 4. **Run Migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

#### 5. **Create Superuser** (for admin access)
```bash
python manage.py createsuperuser
# Follow prompts to create admin account
```

#### 6. **Collect Static Files**
```bash
python manage.py collectstatic --noinput
```

#### 7. **Run Development Server**
```bash
python manage.py runserver
```

The application will be available at: **http://localhost:8000**

---

## 📊 Database Models

### Core Models

#### **UserProfile**
- Central user model linking to Django's User model
- Stores user type (job seeker vs employer)
- Profile image, bio, location, social links

#### **JobSeekerProfile**
- Extends UserProfile with job seeker specific fields
- Headline, experience level, years of experience
- Salary expectations, desired locations
- Portfolio submission status

#### **EmployerProfile**
- Extends UserProfile with employer specific fields
- Company details, industry, size, location
- Verification status, company logo

#### **Portfolio**
- Job seeker's professional portfolio
- Title, summary, skills, public status
- View tracking

#### **WorkSample**
- Individual projects/samples within portfolio
- URL, description, technologies used

#### **Experience & Education**
- Job seeker's work experience and education history
- Company, job title, dates, description

#### **Opportunity**
- Posted job opportunities, internships, scholarships, fellowships
- Salary range, location, required skills
- Application deadline, view/application tracking

#### **Application**
- Job seeker's application to opportunity
- Cover letter, status, rating, notes
- Application and update dates

#### **Interview**
- Interview scheduling and tracking
- Meeting details, duration, link, feedback
- Status tracking (scheduled, completed, cancelled)

#### **AIRecommendation**
- AI-powered candidate matching
- Match score, reason, view tracking

#### **Notification**
- User notifications for important events
- Types: application, interview, message, status change

#### **Skill**
- Reusable skills for opportunities and portfolios
- Category organization

---

## 🔐 Authentication & Authorization

### User Types
1. **Job Seeker** - Can build portfolios, apply for opportunities, track applications
2. **Employer** - Can post opportunities, view applications, schedule interviews

### Login Flow
1. User registers with email and password
2. User selects account type (job seeker/employer)
3. Auto-login after registration
4. Redirect to profile completion page
5. Dashboard access after profile completion

### Permission System
- Job seekers cannot post opportunities or view employer features
- Employers cannot apply for opportunities
- Users can only modify their own profiles and data
- Employers can only manage their own opportunities

---

## 📋 URL Routes

### Authentication
- `GET/POST /register/` - User registration
- `GET/POST /login/` - User login
- `POST /logout/` - User logout

### Profile Management
- `GET/POST /complete-profile/` - Profile completion
- `GET /profile/` - View own profile
- `GET /profile/<id>/` - View other user's profile
- `GET/POST /edit-profile/` - Edit profile

### Job Seeker Routes
- `GET /dashboard/` - Job seeker dashboard
- `GET/POST /portfolio/create/` - Create portfolio
- `GET/POST /portfolio/edit/` - Edit portfolio
- `GET /portfolio/view/` - View own portfolio
- `GET/POST /experience/add/` - Add experience
- `GET/POST /education/add/` - Add education

### Opportunities
- `GET /opportunities/` - List all opportunities (with filters)
- `GET /opportunity/<id>/` - View opportunity details
- `GET/POST /opportunity/<id>/apply/` - Apply for opportunity
- `GET/POST /opportunity/create/` - Create opportunity (employer)
- `GET/POST /opportunity/<id>/edit/` - Edit opportunity (employer)

### Applications & Interviews
- `GET /applications/` - View applications (job seeker)
- `GET /application/<id>/` - View application details
- `GET/POST /interview/<id>/schedule/` - Schedule interview (employer)
- `GET /interviews/` - View scheduled interviews

### Employer Features
- `GET /employer/dashboard/` - Employer dashboard
- `GET /recommendations/` - AI recommendations
- `GET /portfolios/explore/` - Explore portfolios

---

## 🎨 UI/UX Design

### Design Principles
✅ **Clean & Minimal** - No unnecessary clutter
✅ **Professional** - Suitable for job seekers and employers
✅ **Intuitive** - Easy navigation and clear call-to-actions
✅ **Responsive** - Works on desktop, tablet, and mobile
✅ **Accessible** - WCAG compliant, semantic HTML

### Color Scheme
- **Primary**: Blue (#007bff) - Actions and highlights
- **Secondary**: Gray (#6c757d) - Neutral elements
- **Success**: Green (#28a745) - Positive actions
- **Warning**: Orange (#ffc107) - Caution
- **Danger**: Red (#dc3545) - Errors

### Components
- Modern Bootstrap 5 components
- Custom CSS for refinement
- Font Awesome icons throughout
- Smooth transitions and hover effects

---

## 📱 Responsive Design

The application is fully responsive and optimized for:
- **Desktop** (1200px+) - Full layout with sidebar
- **Tablet** (768px - 1199px) - Adjusted spacing
- **Mobile** (< 768px) - Stack layout, touch-friendly buttons

---

## 🔍 Search & Filtering

### Opportunities Search
- Search by title, company name, description
- Filter by opportunity type (job, internship, scholarship, fellowship)
- Filter by experience level (entry, mid, senior)
- Filter by remote status
- Location-based search

### Portfolio Search (Employer)
- Search by job seeker name, headline, skills
- Filter by skills
- Sort by view count

---

## 💾 Database Setup

### Initial Migration
```bash
python manage.py makemigrations
python manage.py migrate
```

### Creating Test Data

#### Via Django Admin:
1. Navigate to `http://localhost:8000/admin/`
2. Login with superuser credentials
3. Add users, opportunities, and other data

#### Via Django Shell:
```bash
python manage.py shell

from oppoapp.models import *
from django.contrib.auth.models import User

# Create test user
user = User.objects.create_user(username='testuser', email='test@example.com', password='TestPass123')
profile = UserProfile.objects.create(user=user, user_type='job_seeker')
job_seeker = JobSeekerProfile.objects.create(user_profile=profile)
```

---

## 🌐 Production Deployment

### Before Going Live

1. **Update settings.py**
```python
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
SECRET_KEY = 'use-environment-variable'
```

2. **Enable Security Headers**
```python
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
X_FRAME_OPTIONS = 'DENY'
```

3. **Configure Database** (use PostgreSQL)
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'opportunity_finder',
        'USER': 'postgres',
        'PASSWORD': 'your-password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

4. **Setup Email Backend**
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
```

5. **Use Environment Variables**
```bash
pip install python-dotenv
# Create .env file with sensitive data
```

### Deployment Options
- **Heroku** - Easy deployment, built-in PostgreSQL
- **AWS** - EC2, RDS, S3 for media
- **DigitalOcean** - VPS with app platform
- **PythonAnywhere** - Python hosting
- **Render** - Modern cloud platform

### Static Files & Media
- Use AWS S3 or similar for media storage
- Configure `STATIC_URL` and `MEDIA_URL` for CDN
- Use `collectstatic` command before deployment

---

## 🧪 Testing

### Running Tests
```bash
python manage.py test
```

### Creating Tests
```bash
# Create test file in oppoapp/tests.py
from django.test import TestCase
from .models import UserProfile

class UserProfileTestCase(TestCase):
    def setUp(self):
        # Test setup
        pass
    
    def test_user_profile_creation(self):
        # Test logic
        pass
```

---

## 🐛 Debugging

### Enable Django Debug Toolbar
```bash
pip install django-debug-toolbar

# Add to INSTALLED_APPS in settings.py
'debug_toolbar',

# Add to urls.py
from django.urls import include, path
from django.conf import settings

if settings.DEBUG:
    import debug_toolbar
    urlpatterns = [
        path('__debug__/', include(debug_toolbar.urls)),
    ] + urlpatterns
```

### Common Issues

**Issue**: Migrations failing
```bash
python manage.py migrate --fake-initial
python manage.py migrate
```

**Issue**: Static files not loading
```bash
python manage.py collectstatic --clear --noinput
```

**Issue**: Import errors
```bash
pip install --upgrade -r requirements.txt
```

---

## 📈 Performance Optimization

### Database Optimization
- Use `select_related()` for foreign keys
- Use `prefetch_related()` for many-to-many
- Add database indexes for frequently queried fields
- Use pagination for large lists

### Frontend Optimization
- Lazy load images
- Minify CSS and JavaScript
- Enable gzip compression
- Use CDN for static files

### Caching
```python
# settings.py
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/1',
    }
}
```

---

## 🔐 Security Best Practices

✅ **CSRF Protection** - Enabled by default
✅ **SQL Injection Prevention** - Django ORM handles parameterized queries
✅ **XSS Prevention** - Auto-escaping in templates
✅ **Password Hashing** - PBKDF2 by default
✅ **Session Security** - HTTPS only in production
✅ **Input Validation** - Form validation and cleaning
✅ **File Upload Security** - Whitelist file types, limit sizes
✅ **API Rate Limiting** - Implement in production

---

## 📞 Support & Maintenance

### Regular Maintenance
- Monitor error logs
- Update dependencies monthly
- Backup database regularly
- Review user accounts and activity
- Update SSL certificates

### User Support
- Contact form
- FAQ page
- Email support
- Help documentation

---

## 📄 License

This project is created for the Opportunity Finder platform. All rights reserved.

---

## 🚀 Future Enhancements

- [ ] REST API with Django REST Framework
- [ ] Email notifications
- [ ] Advanced analytics and reporting
- [ ] Video interview integration
- [ ] Payment integration (scholarships)
- [ ] Social login (Google, LinkedIn)
- [ ] Real-time chat/messaging
- [ ] Mobile native apps (iOS/Android)
- [ ] Advanced AI matching algorithm
- [ ] Blockchain-based credential verification
- [ ] Multi-language support
- [ ] Dark mode toggle

---

## 📚 Additional Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Bootstrap 5 Docs](https://getbootstrap.com/docs/5.0/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Celery for async tasks](https://docs.celeryproject.org/)
- [Docker for containerization](https://www.docker.com/)

---

**Happy coding! 🎉**

For questions or support, please refer to the Django documentation or contact the development team.
