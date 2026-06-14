from django import forms
from .models import Post
from .models import Comment

class PostForm(forms.ModelForm):

    class Meta:

        model = Post

        fields = ['title', 'content']
        
        
#from .models import Comment

class CommentForm(forms.ModelForm):

    class Meta:#data in data
        model = Comment
        fields = ['text']
        