from django import forms
from .models import Document

class DocumentForm(forms.ModelForm):
    class Meta:
        model = Document
        fields = ['file_img','name','institution','description','published','status','file_doc',]

class DocumentEditForm(forms.ModelForm):
    class Meta:
        model = Document
        fields = ['name','description','institution','published','status','file_img','file_doc',]


