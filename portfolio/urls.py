from django.urls import path
from . import views

app_name = 'portfolio'

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about_view, name='about'),
    path('contact/', views.contact_view, name='contact'),
    path('projects/<slug:slug>/', views.project_detail, name='project_detail'),
    path('articles/', views.articles_index, name='articles_index'),
    path('articles/<slug:slug>/', views.article_detail, name='article_detail'),
    path('contact/ajax/', views.contact_ajax, name='contact_ajax'),
    path('sitemap.xml', views.sitemap_xml, name='sitemap_xml'),
    path('robots.txt', views.robots_txt, name='robots_txt'),
]


