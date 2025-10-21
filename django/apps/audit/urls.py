from django.urls import path
from . import views

app_name = 'audit'

urlpatterns = [
    path('dashboard1', views.dashboard1, name='dashboard1'),
    path('dashboard2', views.dashboard2, name='dashboard2'),
    path('dashboard3', views.dashboard3, name='dashboard3'),
    path('report/<str:report_name>', views.report, name='report'),

]


