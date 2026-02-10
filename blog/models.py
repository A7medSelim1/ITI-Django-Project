from django.db import models

# Create your models here.
class Post(models.Model):
    name = models.CharField(max_length=255)
    link = models.CharField(max_length=500, null=True, blank=True)
    catagry = models.SlugField()
    descrip = models.TextField()
    image = models.ImageField(upload_to='static/images/')
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['date_added'] 


class eradet(models.Model):
    name = models.CharField(max_length=255)
    link = models.CharField(max_length=500, null=True, blank=True)
    catagry = models.SlugField()
    descrip = models.TextField()
    image = models.ImageField(upload_to='static/images/')
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['date_added'] 


class eraisl(models.Model):
    name = models.CharField(max_length=255)
    link = models.CharField(max_length=500, null=True, blank=True)
    catagry = models.SlugField()
    descrip = models.TextField()
    image = models.ImageField(upload_to='static/images/')
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['date_added'] 

