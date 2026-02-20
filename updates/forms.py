from django import forms
from .models import FieldUpdate

class FieldUpdateForm(forms.ModelForm):
    class Meta:
        model = FieldUpdate
        fields = ['title', 'message', 'category', 'image']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 4}),
        }
