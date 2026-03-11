"""
Context processors for Opportunity Finder application.
These make data available to all templates automatically.
"""

from oppoapp.models import Notification
from oppoapp.image_utils import (
    get_profile_placeholder,
    get_work_sample_placeholder,
    get_opportunity_placeholder,
    generate_svg_placeholder
)


def unread_notifications(request):
    """
    Pass unread notification count to all templates.
    Only available for authenticated users.
    """
    if request.user.is_authenticated and hasattr(request.user, 'profile') and request.user.profile:
        try:
            unread_count = Notification.objects.filter(
                recipient=request.user.profile,
                read=False
            ).count()
        except Exception:
            unread_count = 0
    else:
        unread_count = 0
    
    return {
        'unread_notifications_count': unread_count,
    }


def image_placeholders(request):
    """
    Add placeholder utilities to all template contexts
    Allows easy access to placeholder functions in templates
    """
    return {
        'get_profile_placeholder': get_profile_placeholder,
        'get_work_sample_placeholder': get_work_sample_placeholder,
        'get_opportunity_placeholder': get_opportunity_placeholder,
        'generate_svg_placeholder': generate_svg_placeholder,
    }
