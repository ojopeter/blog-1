from django.contrib import admin
from .models import Post
# Register your models here.
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title','slug','author','status','publish']
    list_filter = ['publish','created','updated','author']
    search_fields = ['title', 'body']
    prepopulated_fields = {'slug':('title',)}
    show_facets = admin.ShowFacets.ALWAYS
    raw_id_fields = ['author']
    ordering = ['status', 'publish']