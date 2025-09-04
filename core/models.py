from django.db import models

# Create your models here.
class Blog(models.Model):
    title = models.CharField(max_length=200)  
    description = models.TextField()  
   . blog_image = models.ImageField(upload_to='blog_images/')  
    created_at = models.DateTimeField(auto_now_add=True)  

    def __str__(self):   # <-- space between def and __str__
        return self.title
 