from django import forms
from .models import Internship, Application

class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        exclude = ["internship", "applied_on", "user"]  


class InternshipForm(forms.ModelForm):
    class Meta:
        model = Internship
        exclude = ["author", "posted_on",]