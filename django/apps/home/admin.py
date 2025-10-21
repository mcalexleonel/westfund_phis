from django.contrib import admin
from .models import *

admin.site.register(Filter)
admin.site.register(FilterProducts)


admin.site.register(OptionalSection)

admin.site.register(GroupCodes)
admin.site.register(WhoIsCovered)

admin.site.register(HospitalTiers)
admin.site.register(MedicalServices)

admin.site.register(ProviderServices)
admin.site.register(GeneralHealthServices)