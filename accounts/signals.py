from django.db.models.signals import post_save #სიგნალისთვის 
from django.dispatch import receiver 
from .models import Profile

@receiver(post_save,sender=Profile)
def profile_created(sender,instance,created,**kwargs):
    if created:
        Profile.objects.create(user=instance)