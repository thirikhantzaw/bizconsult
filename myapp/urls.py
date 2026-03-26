from django.urls import path
from .views import HomePage,AboutPage,ServicePage,FeaturesPage,QuotePage,TeamPage,TestimonialPage,PagePage,ContactPage

urlpatterns = [
    path('home/', HomePage),
    path('about/', AboutPage),
    path('service/', ServicePage),
    path('features/', FeaturesPage),
    path('quote/', QuotePage),
    path('team/', TeamPage),
    path('testimonial/', TestimonialPage),
    path('404/', PagePage),
    path('contact/', ContactPage)
]