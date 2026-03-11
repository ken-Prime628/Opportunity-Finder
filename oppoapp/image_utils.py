"""
Image Placeholder and Utility Module
Provides placeholder images and image handling utilities
"""
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont
import base64
from django.core.files.base import ContentFile


def generate_placeholder_image(width=300, height=300, text="No Image", bg_color=(124, 58, 237), text_color=(255, 255, 255)):
    """
    Generate a placeholder image with text
    
    Args:
        width: Image width in pixels
        height: Image height in pixels
        text: Text to display on the image
        bg_color: RGB tuple for background color
        text_color: RGB tuple for text color
    
    Returns:
        PIL Image object
    """
    try:
        # Create a new image
        img = Image.new('RGB', (width, height), bg_color)
        draw = ImageDraw.Draw(img)
        
        # Calculate text position (center)
        text_bbox = draw.textbbox((0, 0), text)
        text_width = text_bbox[2] - text_bbox[0]
        text_height = text_bbox[3] - text_bbox[1]
        
        x = (width - text_width) // 2
        y = (height - text_height) // 2
        
        # Draw text
        draw.text((x, y), text, fill=text_color)
        
        return img
    except Exception as e:
        print(f"Error generating placeholder image: {e}")
        # Fallback: create solid color image
        return Image.new('RGB', (width, height), bg_color)


def get_placeholder_base64(width=300, height=300, text="No Image", bg_color=(124, 58, 237)):
    """
    Generate a base64-encoded placeholder image for inline use
    
    Returns:
        Base64 encoded data URL string
    """
    try:
        img = generate_placeholder_image(width, height, text, bg_color)
        
        # Convert to bytes
        buffer = BytesIO()
        img.save(buffer, format='PNG')
        buffer.seek(0)
        
        # Encode to base64
        img_base64 = base64.b64encode(buffer.getvalue()).decode()
        return f"data:image/png;base64,{img_base64}"
    except Exception as e:
        print(f"Error generating base64 placeholder: {e}")
        # Return a minimal SVG placeholder as fallback
        return generate_svg_placeholder(width, height, text)


def generate_svg_placeholder(width=300, height=300, text="No Image", color="#7c3aed"):
    """
    Generate an SVG placeholder as a fallback
    
    Returns:
        Base64 encoded SVG data URL
    """
    svg = f'''
    <svg width="{width}" height="{height}" xmlns="http://www.w3.org/2000/svg">
        <rect width="{width}" height="{height}" fill="{color}"/>
        <text x="50%" y="50%" font-size="24" fill="white" text-anchor="middle" 
              dominant-baseline="middle" font-family="Arial, sans-serif">
            {text}
        </text>
    </svg>
    '''
    svg_base64 = base64.b64encode(svg.strip().encode()).decode()
    return f"data:image/svg+xml;base64,{svg_base64}"


def get_profile_placeholder(name="User", size=200):
    """
    Generate a profile picture placeholder with initials
    
    Args:
        name: User's full name
        size: Image size in pixels
    
    Returns:
        Base64 encoded image data URL
    """
    try:
        # Extract initials
        initials = ''.join([word[0].upper() for word in name.split() if word])[:2] or 'U'
        
        # Color gradient based on initials
        colors = {
            'A': (124, 58, 237),    # Violet
            'B': (99, 102, 241),    # Indigo
            'C': (6, 182, 212),     # Cyan
            'D': (236, 72, 153),    # Pink
            'E': (245, 158, 11),    # Amber
            'F': (34, 197, 94),     # Green
            'G': (59, 130, 246),    # Blue
            'H': (168, 85, 247),    # Purple
        }
        
        # Get color based on first initial
        bg_color = colors.get(initials[0], (124, 58, 237))
        
        img = generate_placeholder_image(size, size, initials, bg_color=bg_color)
        
        # Convert to base64
        buffer = BytesIO()
        img.save(buffer, format='PNG')
        buffer.seek(0)
        
        img_base64 = base64.b64encode(buffer.getvalue()).decode()
        return f"data:image/png;base64,{img_base64}"
    except Exception as e:
        print(f"Error generating profile placeholder: {e}")
        return generate_svg_placeholder(size, size, text='👤', color='#7c3aed')


def get_work_sample_placeholder(title="Work Sample", size=400):
    """
    Generate a work sample/portfolio image placeholder
    
    Returns:
        Base64 encoded image data URL
    """
    try:
        text = title[:20] if len(title) > 20 else title
        bg_color = (6, 182, 212)  # Cyan
        
        return get_placeholder_base64(size, size, text, bg_color)
    except Exception as e:
        print(f"Error generating work sample placeholder: {e}")
        return generate_svg_placeholder(size, size, text='📸', color='#06b6d4')


def get_opportunity_placeholder(size=300):
    """
    Generate an opportunity/job listing placeholder
    
    Returns:
        Base64 encoded image data URL
    """
    try:
        return get_placeholder_base64(size, size, "Opportunity", (245, 158, 11))
    except Exception as e:
        print(f"Error generating opportunity placeholder: {e}")
        return generate_svg_placeholder(size, size, text='💼', color='#f59e0b')
