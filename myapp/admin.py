from django.contrib import admin
from .models import *
# Register your models here.

admin.site.register(HeroModel)
admin.site.register(AboutUsModel)
admin.site.register(ServiceModel)
admin.site.register(FeaturesModel)
admin.site.register(QuoteModel)
admin.site.register(TeamModel)
admin.site.register(TestimonialModel)
admin.site.register(Page404Model)
admin.site.register(ContactModel)

admin.site.register(HeroAboutModel)
admin.site.register(HeroAboutBusinessModel)
admin.site.register(NewsletterModel)