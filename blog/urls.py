from django.urls import path
from . import views

app_name = 'blog'
urlpatterns = [
    path('',views.home, name='blog_home'),
    path('/<int:id>', views.detail, name="blog_detail")
]
