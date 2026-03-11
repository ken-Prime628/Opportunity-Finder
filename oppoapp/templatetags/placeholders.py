"""
Custom Django template tags for image placeholders and utilities
"""
from django import template
from oppoapp.image_utils import (
    get_profile_placeholder,
    get_work_sample_placeholder,
    get_opportunity_placeholder,
    generate_svg_placeholder
)

register = template.Library()


@register.filter
def profile_placeholder(name="User", size=200):
    """
    Template filter to generate profile picture placeholder
    Usage: {{ user.get_full_name|profile_placeholder:300 }}
    """
    return get_profile_placeholder(name, int(size))


@register.filter
def work_sample_placeholder(title="Work Sample", size=400):
    """
    Template filter to generate work sample placeholder
    Usage: {{ sample.title|work_sample_placeholder }}
    """
    return get_work_sample_placeholder(title, int(size))


@register.filter
def opportunity_placeholder(size=300):
    """
    Template filter to generate opportunity placeholder
    Usage: {{ size|opportunity_placeholder }}
    """
    return get_opportunity_placeholder(int(size))


@register.simple_tag
def placeholder_img(width=300, height=300, text="No Image", color="7c3aed"):
    """
    Template tag to generate a placeholder image
    Usage: {% placeholder_img 300 300 "Custom Text" "06b6d4" %}
    """
    return generate_svg_placeholder(width, height, text, f"#{color}")


@register.filter
def img_or_placeholder(image_url, placeholder_type="profile", size=200):
    """
    Template filter to show image if available, otherwise show placeholder
    Usage: 
        {% if user.profile_image %}{{ user.profile_image.url }}{% else %}{{ user.get_full_name|profile_placeholder }}{% endif %}
    
    This filter simplifies that to:
        {{ user.profile_image.url|img_or_placeholder:"profile":200 }}
    """
    if image_url:
        return image_url
    
    if placeholder_type == "profile":
        return get_profile_placeholder("User", int(size))
    elif placeholder_type == "work_sample":
        return get_work_sample_placeholder("Work Sample", int(size))
    elif placeholder_type == "opportunity":
        return get_opportunity_placeholder(int(size))
    else:
        return generate_svg_placeholder(int(size), int(size), "No Image", "#7c3aed")
