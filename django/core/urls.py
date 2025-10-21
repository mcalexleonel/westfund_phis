from django.conf import settings
from django.conf.urls.static import static

from django.contrib import admin
from django.urls import path, include
from django.conf.urls.i18n import i18n_patterns

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home/', include('apps.home.urls')),
    path('', include('apps.login_register.urls')),

]

urlpatterns += i18n_patterns(

    path('audit/', include('apps.audit.urls', namespace='audit')),   

    path('phis/', include('apps.phis.urls', namespace='phis')),   
    
    path('document/', include('apps.document.urls', namespace='document')),   
    path('user/', include('apps.user.urls', namespace='user')),  
    path('customer/', include('apps.customer.urls', namespace='customer')),   

)+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)