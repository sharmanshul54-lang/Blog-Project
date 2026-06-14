
from django.db import models
from django.contrib.auth.models import User

#no user class as we imported it from django.contrib.auth.models import User

class Post(models.Model):

    author = models.ForeignKey(User, on_delete=models.CASCADE)

    title = models.CharField(max_length=200)

    content = models.TextField()
    
    created_at = models.DateTimeField(auto_now_add=True)#pass the date and time when creating a post automaticallu

    def __str__(self):
        return self.title
    

class Comment(models.Model):
    post = models.ForeignKey( Post,on_delete=models.CASCADE,
                     related_name='comments')
    
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.post.title}"
    
class Like(models.Model):

    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name='likes'
    )

    user = models.ForeignKey(User,on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.user.username} likes {self.post.title}"
