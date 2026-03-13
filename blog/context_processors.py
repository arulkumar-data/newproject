from django.conf import settings
from .models import Category


def global_context(request):
    """Make categories and site info available to all templates."""
    return {
        'all_categories': Category.objects.all(),
        'site_name': getattr(settings, 'SITE_NAME', 'TechPulse'),
        'site_tagline': getattr(settings, 'SITE_TAGLINE', ''),
    }
