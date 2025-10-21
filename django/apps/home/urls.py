from django.urls import path
from .views import *

urlpatterns = [

    # The home page
    path('', home, name='home'),

    path('services', services, name='services'),
    path('about', about, name='about'),
    path('portfolio', portfolio, name='portfolio'),
    path('blog', blog, name='blog'),
    path('contact', contact, name='contact'),

]