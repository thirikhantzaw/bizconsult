from django.db import models
from ckeditor.fields import RichTextField
import uuid

# Create your models here.
class HeroModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tag = RichTextField()
    title = RichTextField()
    image = models.ImageField(upload_to='Hero/', null=True, blank=True)
    link = models.URLField(null=True, blank=True)

    def __str__(self):
        return self.tag
    
class AboutUsModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tag = RichTextField(null=True, blank=True)
    title = RichTextField(null=True, blank=True)
    link = models.URLField(null=True, blank=True)

    def __str__(self):
        return self.tag
    
class ServiceModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tag = RichTextField(null=True, blank=True)
    title = RichTextField(null=True, blank=True)
    link = models.URLField(null=True, blank=True)

    def __str__(self):
        return self.tag