from django.urls import path
from . import views

app_name = 'user'

urlpatterns = [
    
    path('profile', views.profile, name='profile'),
    path('profile-settings', views.profileSettings, name='profile_settings'),

    path('list', views.all, name='user_list'),
    path('create', views.create, name='new_user'),
    path('store', views.store, name='store'),
    path('edit/<int:id>', views.show, name='show'),
    path('update/<int:id>', views.update, name='update'),
    path('destroy/<int:id>', views.destroy, name='destroy'),

]