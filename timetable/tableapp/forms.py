from django import forms
from .models import BaseModel, Course

class BaseForm(forms.ModelForm):
    class Meta:
        model = BaseModel
        fields = [
            'name',
            'auditory',
            'group_name',
            'course',
            'start',
            'end',
        ]

