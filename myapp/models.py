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
    
class HeroAboutModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    image = models.ImageField(upload_to='HeroAbout/', null=True, blank=True)
    tag = RichTextField()
    title = RichTextField()
    dec = RichTextField()

    def __str__(self):
        return self.tag
    
class HeroAboutBusinessModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tag = RichTextField()
    title = RichTextField()

    def __str__(self):
        return self.tag
    
class NewsletterModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    image = models.ImageField(upload_to='HeroAbout/', null=True, blank=True)
    tag = RichTextField()
    title = RichTextField()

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
    
class FeaturesModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tag = RichTextField(null=True, blank=True)
    a = RichTextField(null=True, blank=True)
    b = RichTextField(null=True, blank=True)
    c = RichTextField(null=True, blank=True)
    linka = models.URLField(null=True, blank=True)
    linkb = models.URLField(null=True, blank=True)

    def __str__(self):
        return self.tag
    
class QuoteModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tag = RichTextField(null=True, blank=True)
    title = RichTextField(null=True, blank=True)
    link = models.URLField(null=True, blank=True)

    def __str__(self):
        return self.tag
    

class TeamModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tag = RichTextField(null=True, blank=True)
    title = RichTextField(null=True, blank=True)
    link = models.URLField(null=True, blank=True)

    def __str__(self):
        return self.tag
    

class TestimonialModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tag = RichTextField(null=True, blank=True)
    title = RichTextField(null=True, blank=True)
    link = models.URLField(null=True, blank=True)

    def __str__(self):
        return self.tag
    

class Page404Model(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tag = RichTextField(null=True, blank=True)
    title = RichTextField(null=True, blank=True)
    link = models.URLField(null=True, blank=True)

    def __str__(self):
        return self.tag
    
class ContactModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tag = RichTextField(null=True, blank=True)
    title = RichTextField(null=True, blank=True)
    link = models.URLField(null=True, blank=True)

    def __str__(self):
        return self.tag