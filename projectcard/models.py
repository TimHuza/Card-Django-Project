from django.db import models

class CardOne(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='product/%Y/%m/%d/', blank=True)
    
    class Meta:
        verbose_name = 'ProjectCard'
        verbose_name_plural = 'ProjectCards'

    def __str__(self):
        return self.name
    
