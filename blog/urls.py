from django.urls import path
from .views import HomeView, ArticleDetailView, PostCreateView, PostUpdateView, PostDeleteView

app_name = 'blog'
urlpatterns = [
    path('',HomeView.as_view(), name='blog_home'),
    path('article/<slug:slug>', ArticleDetailView.as_view(), name="blog_detail"),
    path('create/', PostCreateView.as_view(), name="blog_create"),
    path('update/edit/<slug:slug>', PostUpdateView.as_view(), name="blog_update"),
    path('delete/<slug:slug>', PostDeleteView.as_view(), name="blog_delete")
]
