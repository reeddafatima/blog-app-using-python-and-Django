# from django.db import models

# class Blog(models.Model):
#     title = models.CharField(max_length=200)  
#     description = models.TextField()  
#     blog_image = models.ImageField(upload_to="blog_images/", blank=True, null=True)  
#     created_at = models.DateTimeField(auto_now_add=True)  

#     def __str__(self):
#         return self.title

from django.db import models

class Blog(models.Model):
    title = models.CharField(max_length=200)  # Blog title
    description = models.TextField()  # Blog content/description
    blog_image = models.ImageField(
        upload_to="blog_images/",  # Folder where images will be stored
        blank=True,                # Image is optional
        null=True
    )
    created_at = models.DateTimeField(auto_now_add=True)  # Automatically add created timestamp

    def __str__(self):
        return self.title
