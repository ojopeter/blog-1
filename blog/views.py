from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Post
from .forms import PostForm, UpdateForm
from django.urls import reverse_lazy,reverse
# Create your views here.
class HomeView(ListView):
    model = Post
    template_name = 'blog/home.html'
    context_object_name = 'posts'
    
    def get_queryset(self):
        return Post.published.all()

class ArticleDetailView(DetailView):
    model = Post
    template_name = 'blog/detail.html'
    # context_object_name = 'post'

class PostCreateView(CreateView):
    model = Post
    form_class = PostForm
    template_name = 'blog/add.html'
    def get_success_url(self):
        return reverse('blog:blog_home')

class PostUpdateView(UpdateView):
    model = Post
    form_class = UpdateForm
    template_name = 'blog/update.html'

class PostDeleteView(DeleteView):
    model = Post
    template_name = 'blog/delete.html'
    success_url = reverse_lazy('blog:blog_home')
    
    