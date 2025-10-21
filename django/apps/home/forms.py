from django import forms
from .models import Filter
from .choices import *

class FilterForm(forms.ModelForm):
    class Meta:
        model = Filter
        fields = ['product','is_open','non_corporate','coverType','coverState']
        
        # widgets = {
		# 	'room_name': forms.TextInput(attrs={'class':'form-control','type':"text", 'id':"floatingInput", 'placeholder':"Enter a chat name"}),
		# 	'room_about': forms.Textarea(attrs={'class':'form-control', 'placeholder':"Description", 'id':"floatingTextarea", 'rows':"8", 'data-autosize':"true", 'style':"min-height: 50px;"}),
		# 	# 'room_image': forms.ImageField(),
		# 	# 'is_private': forms.BooleanField(required=False),
		# }