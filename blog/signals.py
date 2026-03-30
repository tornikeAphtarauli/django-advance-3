from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Post, Comment

@receiver(post_save,sender=Comment)
def increment_post_read_count(sender,instance,created,**kwargs):
    if created:
        post = instance.post
        post.read_count +=1
        post.save()