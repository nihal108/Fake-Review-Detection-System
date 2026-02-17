from django.db import models

# Create your models here.


from django.db import models

class Review(models.Model):
    text = models.TextField()  
    prediction = models.BooleanField()   
    created_at = models.DateTimeField(auto_now_add=True)   


# class ReviewURL(models.Model):
#     text = models.TextField()  
#     prediction = models.BooleanField()   
   

