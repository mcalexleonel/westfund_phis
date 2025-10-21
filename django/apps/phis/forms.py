from django import forms
# from .models import Filter
from .choices import *


# class FilterForm(forms.ModelForm):
#     class Meta:
#         model = Filter
#         fields = ['product','just_open','company','company_open','coverType','coverState','createDate','finishDate']
        
#         # widgets = {
# 		# 	'room_name': forms.TextInput(attrs={'class':'form-control','type':"text", 'id':"floatingInput", 'placeholder':"Enter a chat name"}),
# 		# 	'room_about': forms.Textarea(attrs={'class':'form-control', 'placeholder':"Description", 'id':"floatingTextarea", 'rows':"8", 'data-autosize':"true", 'style':"min-height: 50px;"}),
# 		# 	# 'room_image': forms.ImageField(),
# 		# 	# 'is_private': forms.BooleanField(required=False),
# 		# }

class CoverForm(forms.Form):
    cover_type = forms.CharField(label="Cover Type", max_length=100)

