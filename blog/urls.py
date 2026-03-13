from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('', views.home, name='home'),
    path('search/', views.search, name='search'),
    path('newsletter/signup/', views.newsletter_signup, name='newsletter_signup'),
    path('category/<slug:slug>/', views.category_list, name='category'),
    path('<slug:slug>/', views.article_detail, name='article_detail'),
]
