from django.contrib import admin
from django_summernote.admin import SummernoteModelAdmin
from .models import Category, Tag, Article, AffiliateProduct, NewsletterSubscriber, SidebarBanner


class AffiliateProductInline(admin.TabularInline):
    model = AffiliateProduct
    extra = 1
    fields = ('name', 'price', 'original_price', 'rating', 'affiliate_url', 'cta_text', 'image', 'position')


@admin.register(Article)
class ArticleAdmin(SummernoteModelAdmin):
    summernote_fields = ('content',)
    list_display = ('title', 'category', 'author', 'status', 'is_featured', 'is_trending', 'view_count', 'published_date')
    list_filter = ('status', 'is_featured', 'is_trending', 'category', 'created_date')
    search_fields = ('title', 'content', 'excerpt')
    prepopulated_fields = {'slug': ('title',)}
    list_editable = ('status', 'is_featured', 'is_trending')
    date_hierarchy = 'published_date'
    raw_id_fields = ('author',)
    filter_horizontal = ('tags',)
    inlines = [AffiliateProductInline]

    fieldsets = (
        (None, {
            'fields': ('title', 'slug', 'author', 'category', 'tags')
        }),
        ('Content', {
            'fields': ('excerpt', 'content', 'featured_image', 'featured_image_caption')
        }),
        ('Publishing', {
            'fields': ('status', 'is_featured', 'is_trending', 'published_date')
        }),
        ('SEO', {
            'classes': ('collapse',),
            'fields': ('meta_title', 'meta_description'),
        }),
    )

    def save_model(self, request, obj, form, change):
        if not change:
            obj.author = request.user
        super().save_model(request, obj, form, change)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'order')
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ('order',)
    search_fields = ('name',)


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)


@admin.register(AffiliateProduct)
class AffiliateProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'article', 'price', 'position')
    list_filter = ('article__category',)
    search_fields = ('name', 'article__title')


@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display = ('email', 'subscribed_date', 'is_active')
    list_filter = ('is_active', 'subscribed_date')
    search_fields = ('email',)
    actions = ['deactivate_subscribers']

    @admin.action(description='Deactivate selected subscribers')
    def deactivate_subscribers(self, request, queryset):
        queryset.update(is_active=False)


@admin.register(SidebarBanner)
class SidebarBannerAdmin(admin.ModelAdmin):
    list_display = ('title', 'url', 'is_active', 'order')
    list_editable = ('is_active', 'order')


# Customize admin site header
admin.site.site_header = 'SmartBuyerZone Admin'
admin.site.site_title = 'SmartBuyerZone Admin'
admin.site.index_title = 'Dashboard'
