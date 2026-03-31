from django.shortcuts import render
from .models import *
# Create your views here.

def HomePage(request):
    hero = HeroModel.objects.all()
    context = {
        'hero' : hero
    }
    return render(request, 'index.html', context)

def AboutPage(request):
    aboutus = AboutUsModel.objects.all()
    context = {
        'aboutus' : aboutus
    }
    return render(request, 'about.html', context)

def ServicePage(request):
    service = ServiceModel.objects.all()
    context = {
        'service' : service
    }
    return render(request, 'service.html', context)

def FeaturesPage(request):
    features = FeaturesModel.objects.all()
    context = {
        'features' : features
    }
    return render(request, 'features.html', context)

def QuotePage(request):
    quote = QuoteModel.objects.all()
    context = {
        'features' : quote
    }
    return render(request, 'quote.html', context)

def TeamPage(request):
    context = {
        
    }
    return render(request, 'team.html', context)

def TestimonialPage(request):
    context = {
        
    }
    return render(request, 'testimonial.html', context)

def PagePage(request):

    context = {
        
    }
    return render(request, '404.html', context)

def ContactPage(request):
    context = {
        
    }
    return render(request, 'contact.html', context)