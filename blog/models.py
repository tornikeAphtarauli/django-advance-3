from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Post(models.Model):
    STATUS_CHOICES = []
    title = models.CharField()
    body = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    status = models.CharField(choices=STATUS_CHOICES)
    created = models.DateTimeField(auto_now_add=True)
    read_count = models.PositiveIntegerField(default=0)

class Comment(models.Model):
    MOOD_CHOICES = []
    post = models.ForeignKey(Post,on_delete=models.CASCADE,related_name="comments")
    author = models.ForeignKey(User,on_delete=models.CASCADE)
    body = models.TextField()
    mood = models.CharField(choices=MOOD_CHOICES)
    created = models.DateTimeField(auto_now_add=True)

