from django.db import models
from django.db.models import Q, constraints
from django.contrib.auth.models import User


# Create your models here.

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE,related_name='profile')
    profile_image = models.ImageField(upload_to='image/',blank=True, null=True)
    bio = models.TextField(max_length=300, blank=True, null=True)
    age = models.IntegerField()


class Cateogory(models.Model):
    name = models.CharField(max_length=100)


class PublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(published=True)


class Post(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    user = models.ForeignKey(User, on_delete=models.PROTECT)
    category = models.ManyToManyField(Cateogory,blank=True)
    published = models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    objects = models.Manager()
    is_published = PublishedManager()

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['user', 'title'], name='unique_post_title_per_user')
        ]
        permissions = [
            ("can_publish_post", "Can publish post"),
        ]