from django import forms
from .models import Movie  # assuming you have a Movie model
class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = "__all__"