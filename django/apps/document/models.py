""" from turtle import position """
from django.db import models
from django.contrib.auth.models import User

class Document(models.Model):
    # user = models.OneToOneField(User, on_delete=models.CASCADE)

    name = models.CharField(max_length=255, blank=False)
    description = models.CharField(max_length=255, blank=True)
    institution = models.CharField(max_length=255, blank=True)
    published = models.CharField(max_length=255, blank=True)
    status = models.CharField(max_length=255, null=False)
    file_img = models.ImageField(default='document/img/default.jpg', upload_to='document/img')
    file_doc = models.FileField(default='document/file/default.txt', upload_to='document/file')

    class Meta:
        db_table = 'documents'

