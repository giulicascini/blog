from django import forms
from .models import Page


class PageForm(forms.ModelForm):
    class Meta:
        model = Page
        fields = ["title", "subtitle", "content", "image"]
        widgets = {
            "content": forms.Textarea(attrs={"class": "form-control", "rows": 5}),
        }
