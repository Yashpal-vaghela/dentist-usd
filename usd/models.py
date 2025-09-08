from django.db import models

# Create your models here.
class BeforeAfter(models.Model):
    img = models.ImageField(upload_to='SEO')
    

class Influncer(models.Model):
    img = models.ImageField(upload_to='SEO')
    

   