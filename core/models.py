from django.db import models
from django.db import models

from django.contrib.auth.models import AbstractUser
class User(AbstractUser):
    pass


# Create your models here.
class Blog(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    desscription = models.TextField()
    blog_image = models.ImageField(upload_to='blog_images/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    


# 1-  create repo on github
# 2- initialize repo ibn Code
# 3- add remote origin
# 4- git add .
# 5- git commit -m "initial commit"
# 6- git push -u origin main


# stagged files one by one
# git commit -m "blog creation + update"
# git push origin main