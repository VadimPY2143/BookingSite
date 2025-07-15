from django import forms
from Object.models import CreateObject, Review


class CreateObjForm(forms.ModelForm):
    class Meta:
        model = CreateObject
        fields = '__all__'

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'text']
