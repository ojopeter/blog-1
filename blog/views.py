from django.shortcuts import render, get_object_or_404
from .models import Post
# Create your views here.
def home(request):
    posts = Post.published.all()
    return render(request, 'blog/home.html',{'posts':posts})

def detail(request, id):
    post =get_object_or_404(Post, id=id, status=Post.Status.PUBLISHED)
    return render(request, 'blog/detail.html',{'post':post})
