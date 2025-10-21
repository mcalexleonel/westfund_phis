from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Filter(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)

    product = models.CharField(max_length=20, default='Combined')
    is_open = models.BooleanField(default=True)
    non_corporate = models.BooleanField(default=True)

    coverType = models.CharField(max_length=20, default='Select')
    coverState = models.CharField(max_length=10, default='Select')

    company1 = models.CharField(max_length=20, default='b7d5ecf0-c19c-498a-bd25-18749c768954')  # Westfund fund id
    page_hosp1 = models.SmallIntegerField(default=1)
    page_extr1 = models.SmallIntegerField(default=1)
    page_comb1 = models.SmallIntegerField(default=1)

    list_groupcode = models.JSONField(default=list)
    list_whoiscovered = models.JSONField(default=list)
    list_hospitaltier = models.JSONField(default=list)
    list_medicalservices = models.JSONField(default=list)
    list_providerservices = models.JSONField(default=list)
    list_generalhealthservices = models.JSONField(default=list)

    company2 = models.CharField(max_length=20, default='b7d5ecf0-c19c-498a-bd25-18749c768954')  # Westfund fund id
    page_hosp2 = models.SmallIntegerField(default=1)
    page_extr2 = models.SmallIntegerField(default=1)
    page_comb2 = models.SmallIntegerField(default=1)

    num_rows = models.SmallIntegerField(default=10)

    class Meta:
        db_table = 'filters' 

###########

class FilterProducts(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True)
    fundItem = models.CharField(max_length=50, blank=True, null=True)
    fundName = models.CharField(max_length=50, blank=True, null=True)
    productItem = models.CharField(max_length=50, blank=True, null=True)
    productName = models.CharField(max_length=50, blank=True, null=True)
    premiumNoRebate = models.FloatField(blank=True, null=True)

    class Meta:
        db_table = 'Filter_Products' 

###########


class OptionalSection(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True)
    groupcode = models.JSONField(default=list)
    whoiscovered = models.JSONField(default=list)
    hospitaltier = models.JSONField(default=list)
    medicalservice = models.JSONField(default=list)
    providerservice = models.JSONField(default=list)
    generalhealthservice = models.JSONField(default=list)

    class Meta:
        db_table = 'Filter_OptionalSection' 


class GroupCodes(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True)
    groupcode = models.CharField(max_length=50)
    
    class Meta:
        db_table = 'Filter_GroupCodes' 

class WhoIsCovered(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True)
    whoiscovered = models.CharField(max_length=50)
    
    class Meta:
        db_table = 'Filter_WhoIsCovered' 

class HospitalTiers(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True)
    hospitaltier = models.CharField(max_length=50)
    
    class Meta:
        db_table = 'Filter_HospitalTiers' 

class MedicalServices(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True)
    medicalservice = models.CharField(max_length=50)
    
    class Meta:
        db_table = 'Filter_MedicalServices' 


class ProviderServices(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True)
    providerservice = models.CharField(max_length=50)
    
    class Meta:
        db_table = 'Filter_ProviderServices' 

class GeneralHealthServices(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True)
    generalhealthservice = models.CharField(max_length=50)
    
    class Meta:
        db_table = 'Filter_GeneralHealthServices' 

###########

class TableCompanies1(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True)
    funditemid = models.CharField(max_length=50)
    name = models.CharField(max_length=100)
    num = models.IntegerField()
    
    class Meta:
        db_table = 'Filter_Companies1' 

class TableCovers1(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True)
    productItem = models.CharField(max_length=50)
    cover = models.CharField(max_length=100)
    price = models.FloatField()
    link = models.URLField( blank=True, null=True)
    
    class Meta:
        db_table = 'Filter_Cover1' 

class TableCompanies2(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True)
    funditemid = models.CharField(max_length=50)
    name = models.CharField(max_length=100)
    num = models.IntegerField()
    
    class Meta:
        db_table = 'Filter_Companies2' 

class TableCovers2(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True)
    productItem = models.CharField(max_length=50)
    cover = models.CharField(max_length=100)
    price = models.FloatField()
    link = models.URLField( blank=True, null=True)

    class Meta:
        db_table = 'Filter_Cover2' 

        