from django.db import models
from django.urls import reverse
from django.utils import timezone
from django.contrib.auth.models import User
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=50, blank=True, help_text='CSS icon class, e.g. fas fa-laptop')
    order = models.IntegerField(default=0)
    meta_title = models.CharField(max_length=160, blank=True)
    meta_description = models.TextField(max_length=300, blank=True)

    class Meta:
        ordering = ['order', 'name']
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('blog:category', kwargs={'slug': self.slug})

    def published_articles(self):
        return self.articles.filter(status='published')


class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(max_length=50, unique=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Article(models.Model):
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
    ]

    title = models.CharField(max_length=250)
    slug = models.SlugField(max_length=250, unique=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='articles')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='articles')
    tags = models.ManyToManyField(Tag, blank=True, related_name='articles')
    excerpt = models.TextField(max_length=500, help_text='Short summary shown on article cards')
    content = models.TextField(help_text='Full article content (HTML supported)')
    featured_image = models.ImageField(upload_to='articles/%Y/%m/', blank=True, null=True)
    featured_image_caption = models.CharField(max_length=200, blank=True)

    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft')
    is_featured = models.BooleanField(default=False, help_text='Show in hero section on homepage')
    is_trending = models.BooleanField(default=False, help_text='Show in trending sidebar')

    view_count = models.PositiveIntegerField(default=0)
    reading_time = models.PositiveIntegerField(default=5, help_text='Estimated reading time in minutes')

    meta_title = models.CharField(max_length=160, blank=True, help_text='SEO title (defaults to article title)')
    meta_description = models.TextField(max_length=300, blank=True, help_text='SEO description (defaults to excerpt)')

    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)
    published_date = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-published_date']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        if self.status == 'published' and not self.published_date:
            self.published_date = timezone.now()
        if not self.meta_title:
            self.meta_title = self.title
        if not self.meta_description:
            self.meta_description = self.excerpt
        # Calculate reading time (avg 200 words/min)
        word_count = len(self.content.split()) if self.content else 0
        self.reading_time = max(1, word_count // 200)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('blog:article_detail', kwargs={'slug': self.slug})

    def increment_views(self):
        self.view_count += 1
        self.save(update_fields=['view_count'])


class AffiliateProduct(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='affiliate_products')
    name = models.CharField(max_length=200)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    description = models.TextField(max_length=500, blank=True)
    affiliate_url = models.URLField(help_text='Affiliate link URL')
    price = models.CharField(max_length=50, blank=True, help_text='Display price, e.g. $299.99')
    original_price = models.CharField(max_length=50, blank=True, help_text='Original price for showing discount')
    rating = models.DecimalField(max_digits=2, decimal_places=1, default=0, help_text='Rating out of 5')
    cta_text = models.CharField(max_length=50, default='Check Price', help_text='Call-to-action button text')
    position = models.PositiveIntegerField(default=0, help_text='Order within the article')

    class Meta:
        ordering = ['position']

    def __str__(self):
        return f"{self.name} ({self.article.title})"


class NewsletterSubscriber(models.Model):
    email = models.EmailField(unique=True)
    subscribed_date = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-subscribed_date']

    def __str__(self):
        return self.email


class SidebarBanner(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='banners/')
    url = models.URLField(help_text='Affiliate or promotional link')
    alt_text = models.CharField(max_length=200, blank=True)
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title
