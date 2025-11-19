from django import forms 
from .models import Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title','body','author','status']
        widgets = {
            'title': forms.TextInput(attrs={'class':'form-control','placeholder':'Title'}),
            'body': forms.Textarea(attrs={'class':'form-control','placeholder':'Enter a post'}),
            'author': forms.Select(attrs={'class':'form-control'}),
            'status': forms.Select(attrs={'class':'form-control'}),

        }

class UpdateForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title','body','status']
        widgets = {
            'title':forms.TextInput(attrs={'class':'form-control'}),
            'body': forms.Textarea(attrs={'class':'form-control','placeholder':'Enter a post'}),
            'status': forms.Select(attrs={'class':'form-control'}),
        }