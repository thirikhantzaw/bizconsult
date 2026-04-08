from django.shortcuts import render
from .models import *
# Create your views here.

def HomePage(request):
    hero = HeroModel.objects.all()
    heroabout = HeroAboutModel.objects.all()
    heroaboutbusiness = HeroAboutBusinessModel.objects.all()
    newsletter = NewsletterModel.objects.all()
    context = {
        'hero' : hero,
        'heroabout' : heroabout,
        'heroaboutbusiness' : heroaboutbusiness,
        'newsletter' : newsletter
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
        'quote' : quote
    }
    return render(request, 'quote.html', context)

def TeamPage(request):
    team = TeamModel.objects.all()
    context = {
        'team' : team
    }
    return render(request, 'team.html', context)

def TestimonialPage(request):
    testimonial = TestimonialModel.objects.all()
    context = {
        'testimonial' : testimonial
    }
    return render(request, 'testimonial.html', context)

def PagePage(request):
    page404 = Page404Model.objects.all()
    context = {
        'page404' : page404
    }
    return render(request, '404.html', context)

def ContactPage(request):
    contact = ContactModel.objects.all()
    context = {
        'contact' : contact
    }
    return render(request, 'contact.html', context)