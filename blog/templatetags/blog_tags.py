from django import template
from django.utils.safestring import mark_safe
import re

register = template.Library()


@register.filter
def reading_time(minutes):
    """Display reading time in a friendly format."""
    if minutes <= 1:
        return "1 min read"
    return f"{minutes} min read"


@register.filter
def strip_tags_truncate(value, length=150):
    """Strip HTML tags and truncate text."""
    clean = re.sub(r'<[^>]+>', '', str(value))
    if len(clean) > length:
        return clean[:length].rsplit(' ', 1)[0] + '...'
    return clean


@register.simple_tag
def share_url(article, platform):
    """Generate social sharing URLs."""
    import urllib.parse
    url = urllib.parse.quote(f"https://yoursite.com{article.get_absolute_url()}")
    title = urllib.parse.quote(article.title)

    urls = {
        'twitter': f'https://twitter.com/intent/tweet?url={url}&text={title}',
        'facebook': f'https://www.facebook.com/sharer/sharer.php?u={url}',
        'linkedin': f'https://www.linkedin.com/sharing/share-offsite/?url={url}',
        'whatsapp': f'https://wa.me/?text={title}%20{url}',
        'email': f'mailto:?subject={title}&body=Check%20out%20this%20article:%20{url}',
    }

    return urls.get(platform, '#')


@register.filter
def star_rating(value):
    """Convert a decimal rating to star HTML."""
    try:
        rating = float(value)
    except (ValueError, TypeError):
        return ''

    full_stars = int(rating)
    half_star = 1 if rating - full_stars >= 0.5 else 0
    empty_stars = 5 - full_stars - half_star

    html = '<span class="stars">'
    html += '★' * full_stars
    if half_star:
        html += '½'
    html += '☆' * empty_stars
    html += '</span>'
    return mark_safe(html)
