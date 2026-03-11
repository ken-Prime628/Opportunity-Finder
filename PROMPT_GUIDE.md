# 🎯 Opportunity Finder - UI Generation Prompt Guide

This document provides a detailed prompt template for generating additional UI code, components, and features for the Opportunity Finder Django web application.

---

## 📝 Generic UI Prompt Template

### When You Need New Templates/Features

**Use this template to generate additional UI code:**

```
Generate Django template(s) and corresponding view function(s) for the Opportunity Finder 
application with the following requirements:

**Feature/Page**: [Feature Name]
**User Type**: [Job Seeker / Employer / Both]
**Purpose**: [What the page/feature does]

**Requirements**:
- [Requirement 1]
- [Requirement 2]
- [Requirement 3]

**Layout**:
- [Sidebar / Full-width / Two-column]
- [Include forms / Read-only / Mixed]

**Data to Display**:
- [Field 1]
- [Field 2]
- [Field 3]

**Actions**:
- [Action 1 - e.g., Edit, Delete, Submit]
- [Action 2]

**Styling**:
- Use Bootstrap 5 classes
- Match the existing color scheme (primary blue, success green)
- Include appropriate Font Awesome icons
- Ensure mobile responsiveness
- Use the consistent card design pattern

**Integrate With Models**:
- Use the existing models from models.py
- Follow the established form validation patterns
- Maintain permission checks as per views.py

The template should:
1. Extend base.html
2. Use Django templating syntax
3. Include proper error handling
4. Have CSRF token for forms
5. Follow the existing UI patterns
6. Be production-ready
```

---

## 🎨 Specific Feature Prompts

### 1. Portfolio Management Page

```
Generate comprehensive portfolio management templates with forms for:
- Portfolio CRUD operations
- Work sample management (add, edit, delete)
- Skill tagging
- Portfolio editing form
- Portfolio preview page

Requirements:
- User can upload work samples with images
- Drag-and-drop reordering of work samples
- Skill selection from existing skills
- Public/Private toggle
- Portfolio preview before publish
- View count display
- Responsive image gallery

Use models:
- Portfolio
- WorkSample
- Skill

Forms to use:
- PortfolioForm
- WorkSampleForm

Style with:
- Card-based layout
- Grid system for work samples
- Modal dialogs for quick-add
- Toast notifications for actions
```

### 2. Application Management Dashboard

```
Generate an advanced application tracking interface with:
- Timeline view of application status
- Filtering and sorting
- Bulk actions (accept/reject multiple)
- Application notes and internal comments
- Rating system
- Status change history
- Email templates for notifications

Display fields:
- Candidate name and avatar
- Applied position
- Applied date
- Current status
- Rating
- Interview date (if scheduled)
- Next action

Interactive features:
- Change status with dropdown
- Add internal notes
- Schedule interview
- Send message (future feature)
- Download CV

Use models:
- Application
- Interview
- Notification

Ensure proper permission checking for employers only.
```

### 3. Interview Scheduling and Management

```
Generate interview scheduling interface with:
- Calendar view of scheduled interviews
- Interview detail page
- Reschedule functionality
- Video meeting link generation
- Interview feedback form
- Interview reminders

Features:
- Date/time picker
- Interview type selection
- Meeting link (Zoom, Google Meet, etc.)
- Notes for interviewer
- Feedback after interview
- Rating system
- Status tracking

Include:
- Timezone aware scheduling
- Interview reminders
- Calendar export
- Conflict detection

Use models:
- Interview
- Application

Permission model:
- Employers can schedule
- Job seekers can view and reschedule
- Auto-notifications for both parties
```

### 4. AI Recommendations Dashboard

```
Generate AI recommendations interface showing:
- List of recommended candidates for each opportunity
- Match score with visual representation (progress bar)
- Candidate preview cards
- Reason for recommendation
- One-click actions to view profile/application
- Filter by match score range
- Sort options

Display components:
- Candidate avatar and basic info
- Match score percentage (0-100)
- Top matching skills
- Experience level badge
- Location information
- Quick view portfolio button
- Contact candidate button (future)

Use models:
- AIRecommendation
- JobSeekerProfile
- Opportunity

Include:
- Mark as viewed functionality
- Bulk actions (add to shortlist)
- Export recommendations
- Refine filters (by skill, location, experience)
```

### 5. Employer's Applicant Tracker

```
Generate a comprehensive applicant tracking system (ATS) with:
- Kanban board showing application stages
- List view with advanced filtering
- Bulk operations
- Candidate comparison
- Interview scheduling
- Rating and notes

Kanban stages:
- Applied
- Under Review
- Shortlisted
- Interviews Scheduled
- Offer Extended
- Rejected

List view columns:
- Candidate name and photo
- Applied date
- Current stage
- Rating (1-5 stars)
- Interview date
- Last activity

Features:
- Drag-drop candidates between stages
- Add internal notes
- Schedule interview
- Change rating
- View full application/portfolio
- Send message to candidate

Use models:
- Application
- Interview
- Rating field

Include:
- Export applicant list
- Filter and search
- Sorting options
- Bulk email (future)
```

### 6. Job Seeker Dashboard Enhanced

```
Generate an advanced job seeker dashboard with:
- Statistics cards (applications, success rate, etc.)
- Application status summary
- Recent interviews
- Portfolio performance
- Recommended opportunities
- Quick actions

Premium features:
- Profile completion progress
- Salary expectation vs market
- Skill gap analysis
- Application success rate by company
- Interview conversion rate

Sections:
1. Overview Cards
   - Total applications
   - Shortlisted count
   - Interview scheduled
   - Acceptance rate

2. Application Analytics
   - Status breakdown (pie chart)
   - Application timeline (line chart)
   - Top applied positions

3. Recommended Opportunities
   - Based on profile matching
   - Personalized recommendations

4. Interview Prep
   - Upcoming interviews
   - Interview type
   - Quick preparation tips

Use models:
- Application
- Interview
- Portfolio
- Opportunity
- AIRecommendation (reverse)

Include charts:
- Chart.js for visualizations
- Real-time statistics
- Performance metrics
```

---

## 📋 Complete Feature Prompt Example

Here's a complete example you can adapt:

```
Generate the following for Opportunity Finder Django application:

FEATURE: Portfolio Analytics & Performance Page

User Type: Job Seekers only

PURPOSE: 
Job seekers should view how their portfolio is performing, including views, 
access statistics, and recommendations for improvement.

VIEWS TO GENERATE:
1. portfolio_analytics - Main analytics dashboard
2. portfolio_editor - Rich editor for portfolio

TEMPLATES:
1. portfolio/analytics.html - Analytics dashboard
2. portfolio/editor.html - Portfolio rich editor

MODELS INVOLVED:
- Portfolio (exists)
- Skill (exists)

FEATURES:
1. Portfolio Stats
   - Total views
   - Views trend (30 days)
   - Most viewed work samples
   - Geographic distribution of viewers
   - Skill recommendations based on opportunity trends

2. Work Sample Analytics
   - Individual sample view counts
   - Click-through rate to sample details
   - Most effective samples

3. Profile Completeness
   - Visual progress indicator
   - Suggestions for missing data
   - Impact on visibility

4. Recommended Improvements
   - Missing skills to add
   - Portfolio suggestions
   - Skill demand analysis

FORMS:
- PortfolioForm (existing)
- WorkSampleForm (existing)

UI SPECIFICATIONS:
- Use Bootstrap 5 grid system
- Include charts (Chart.js or similar)
- Responsive design
- Card-based layout
- Color coding for metrics
- Font Awesome icons

STYLING:
- Match existing color scheme
- Primary blue (#007bff) for highlights
- Gray (#6c757d) for secondary elements
- Success green (#28a745) for positive trends

FUNCTIONALITY:
1. Real-time data updates
2. Date range selection for analytics
3. Export analytics as PDF
4. Social sharing recommendations
5. Skills trending widget
6. Opportunity matching insights

SECURITY:
- Only portfolio owner can access analytics
- Check permission in view
- CSRF protection for forms
- Input validation

RESPONSIVE:
- Desktop: Charts side-by-side
- Tablet: Charts stacked
- Mobile: Single column layout

DATABASE QUERIES:
- Optimize with select_related/prefetch_related
- Use annotations for statistics
- Cache expensive calculations

The generated code should be:
- Production-ready
- Following existing code patterns
- Properly commented
- With error handling
- Mobile responsive
- Accessible (WCAG AA)
```

---

## 🔧 View Function Prompt Template

```
Generate a Django view function for Opportunity Finder with:

**View Name**: [view_function_name]
**User Type Restriction**: [job_seeker / employer / authenticated]
**HTTP Methods**: [GET / POST / GET+POST]

**Purpose**: [What the view does]

**Required Parameters**:
- [Parameter 1]: [Type] - [Description]
- [Parameter 2]: [Type] - [Description]

**Database Operations**:
- [Query 1]: [Description]
- [Query 2]: [Description]

**Form Handling**:
- Form: [FormName]
- On Valid: [Action]
- On Invalid: [Action]

**Redirect Behavior**:
- On Success: [URL name]
- On Fail: [URL name]
- On Permission Denied: [URL name]

**Context Variables**:
- [Variable 1]: [Type] - [Use]
- [Variable 2]: [Type] - [Use]

**Template to Render**: [template_name.html]

**Permission Checks**:
- [Check 1]
- [Check 2]

**Error Handling**:
- Handle 404: [How]
- Handle 403: [How]

**Features**:
- [Feature 1]
- [Feature 2]
- [Feature 3]

Follow patterns from existing views.py:
- Use @login_required decorator
- Check user type with request.user.profile.user_type
- Use get_object_or_404 for safety
- Validate ownership before modification
- Create notifications where appropriate
```

---

## 🎯 Form Prompt Template

```
Generate a Django form for Opportunity Finder with:

**Form Name**: [FormName]
**Model**: [ModelName] (if based on model)

**Fields**:
1. [field_name] - [Type] - [Required/Optional]
   - Label: [Display label]
   - Help text: [Helper message]
   - Initial/Default: [Value]
   - Validation: [Rules]

2. [field_name] - [Type]
   - ...

**Custom Validation**:
- [Validation rule 1]
- [Validation rule 2]

**Widgets**:
- [Field]: [Widget type] - attributes: [attrs]

**Styling**:
- Add CSS classes: form-control, form-select
- Bootstrap 5 integration
- Error message styling: text-danger

**Special Features**:
- [Feature 1]
- [Feature 2]

The form should:
- Inherit from ModelForm (if applicable)
- Include custom clean methods
- Provide user-friendly error messages
- Work with existing template rendering
```

---

## ✅ Best Practices for Code Generation

### 1. Follow Existing Patterns
- Use existing form structure from forms.py
- Follow view organization from views.py
- Match template inheritance patterns
- Use consistent styling approach

### 2. Security
- Always use `@login_required` decorator
- Check user type and ownership
- Use `get_object_or_404` for safety
- Protect against CSRF
- Validate all inputs
- Escape output in templates

### 3. Performance
- Use `select_related()` for ForeignKey
- Use `prefetch_related()` for many-to-many
- Implement pagination for large results
- Cache where appropriate
- Minimize database queries

### 4. Responsiveness
- Use Bootstrap 5 grid system
- Test on mobile devices
- Use viewport meta tag
- Optimize image sizes
- Mobile-first approach

### 5. Accessibility
- Semantic HTML
- ARIA labels where needed
- Color contrast compliance
- Keyboard navigation support
- Form labels associated with inputs

### 6. User Experience
- Clear call-to-action buttons
- Helpful error messages
- Loading indicators
- Confirmation dialogs for destructive actions
- Success feedback

---

## 🔌 Additional Component Prompts

### Notification System
```
Generate notification components showing:
- Toast notifications
- Bell icon with unread count
- Notification dropdown menu
- Mark as read functionality
- Notification history page

Types:
- Application received
- Application status changed
- Interview scheduled
- Interview reminder
- System announcements

Use models:
- Notification
```

### Search & Filter
```
Generate advanced search and filter components for:
- Opportunities listings
- Portfolio search (for employers)
- Applicant search

Features:
- Multi-select filters
- Date range selection
- Skill-based filtering
- Location-based filtering
- Salary range slider
- Real-time search suggestions

Use Ajax for:
- Real-time search results
- Filter previews
```

### Pagination
```
Generate pagination components that:
- Handle large result sets
- Display page numbers
- Show results per page selector
- Include prev/next buttons
- Display total results count

Requirements:
- Bootstrap 5 styled
- Mobile responsive
- SEO-friendly URLs
- Configurable items per page
```

---

## 📌 Key Points When Requesting Code

1. **Always specify the model(s)** involved
2. **Mention the user type** (job seeker/employer)
3. **List all required fields** to display
4. **Describe actions/buttons** needed
5. **Specify styling preferences** (colors, layout)
6. **Request permission checks** if sensitive
7. **Ask for form validation** details
8. **Request responsive design** confirmation
9. **Ask for error handling**
10. **Request documentation** in comments

---

##  🎉 You're Ready!

Use the prompts above to generate any new features or pages for Opportunity Finder. The AI assistant will generate code that:
- ✅ Follows Django best practices
- ✅ Matches your existing code style
- ✅ Integrates with your models
- ✅ Includes proper security
- ✅ Is mobile responsive
- ✅ Includes helpful comments
- ✅ Is production-ready

**Happy coding!**
