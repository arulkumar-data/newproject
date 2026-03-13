from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Article, Category, NewsletterSubscriber, SidebarBanner


def home(request):
    """Homepage with featured articles, latest posts, and category previews."""
    featured_articles = Article.objects.filter(
        status='published', is_featured=True
    ).select_related('category', 'author')[:5]

    latest_articles = Article.objects.filter(
        status='published'
    ).select_related('category', 'author')[:9]

    categories = Category.objects.all()

    # Get a few articles per category for the category sections
    category_articles = {}
    for cat in categories:
        articles = cat.published_articles().select_related('author')[:4]
        if articles:
            category_articles[cat] = articles

    context = {
        'featured_articles': featured_articles,
        'latest_articles': latest_articles,
        'category_articles': category_articles,
    }
    return render(request, 'blog/home.html', context)


def article_detail(request, slug):
    """Single article page with full content, sidebar, and affiliate products."""
    article = get_object_or_404(
        Article.objects.select_related('category', 'author').prefetch_related('tags', 'affiliate_products'),
        slug=slug,
        status='published'
    )

    # Increment view count
    article.increment_views()

    # Related articles (same category, exclude current)
    related_articles = Article.objects.filter(
        status='published', category=article.category
    ).exclude(id=article.id).select_related('category', 'author')[:4]

    # Trending articles for sidebar
    trending_articles = Article.objects.filter(
        status='published', is_trending=True
    ).exclude(id=article.id).select_related('category')[:5]

    # Sidebar banners
    banners = SidebarBanner.objects.filter(is_active=True)[:3]

    context = {
        'article': article,
        'related_articles': related_articles,
        'trending_articles': trending_articles,
        'banners': banners,
    }
    return render(request, 'blog/article_detail.html', context)


def category_list(request, slug):
    """List of articles in a specific category with pagination."""
    category = get_object_or_404(Category, slug=slug)
    articles_list = Article.objects.filter(
        status='published', category=category
    ).select_related('category', 'author')

    paginator = Paginator(articles_list, 12)
    page = request.GET.get('page')
    articles = paginator.get_page(page)

    context = {
        'category': category,
        'articles': articles,
    }
    return render(request, 'blog/category.html', context)


def search(request):
    """Search articles by title and content."""
    query = request.GET.get('q', '')
    articles_list = Article.objects.filter(status='published')

    if query:
        articles_list = articles_list.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query) |
            Q(excerpt__icontains=query)
        ).select_related('category', 'author')

    paginator = Paginator(articles_list, 12)
    page = request.GET.get('page')
    articles = paginator.get_page(page)

    context = {
        'query': query,
        'articles': articles,
    }
    return render(request, 'blog/search_results.html', context)


def newsletter_signup(request):
    """AJAX endpoint for newsletter email subscription."""
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        if not email:
            return JsonResponse({'success': False, 'message': 'Please enter a valid email.'})

        if NewsletterSubscriber.objects.filter(email=email).exists():
            return JsonResponse({'success': False, 'message': 'This email is already subscribed!'})

        try:
            NewsletterSubscriber.objects.create(email=email)
            return JsonResponse({'success': True, 'message': 'Thank you for subscribing!'})
        except Exception:
            return JsonResponse({'success': False, 'message': 'An error occurred. Please try again.'})

    return JsonResponse({'success': False, 'message': 'Invalid request.'})
