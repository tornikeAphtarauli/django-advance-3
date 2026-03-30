from django.db import models
from django.contrib.auth.models import User #- დათაბეიზში გაკეტებული user მოდელი
from django.db.models.signals import post_save #სიგნალისთვის 
from django.dispatch import receiver 

# Create your models here.

class Profile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE,related_name="posts")
    bio = models.TextField(blank=True)

#@receiver(post_save,sender=User)
#def profile_create(sender,created,instance,**kwargs):
#    if created:
#        Profile.objects.create(user=instance)