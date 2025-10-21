from django.urls import path
from . import views

app_name = 'phis'

urlpatterns = [
    path('phis_app', views.phis_app, name='phis_app'),
    path('agent', views.agent, name='agent'),
    
    path('steps_start', views.steps_start, name='steps_start'),
    path('steps_get/<int:step>', views.steps_get, name='steps_get'),
    path('steps_post', views.steps_post, name='steps_post'),

    path('report', views.report, name='report'),

]
