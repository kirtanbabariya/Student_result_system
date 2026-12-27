from django import forms
from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            "roll_no",
            "name",
            "student_class",
            "english",
            "maths",
            "science",
            "social_science",
            "computer",
        ]
        widgets = {
            "roll_no": forms.TextInput(attrs={"class": "form-control", "placeholder": "e.g. 101"}),
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Full name"}),
            "student_class": forms.Select(attrs={"class": "form-select"}),
            "english": forms.NumberInput(attrs={"class": "form-control", "min": 0, "max": 100}),
            "maths": forms.NumberInput(attrs={"class": "form-control", "min": 0, "max": 100}),
            "science": forms.NumberInput(attrs={"class": "form-control", "min": 0, "max": 100}),
            "social_science": forms.NumberInput(attrs={"class": "form-control", "min": 0, "max": 100}),
            "computer": forms.NumberInput(attrs={"class": "form-control", "min": 0, "max": 100}),
        }

class SearchForm(forms.Form):
    query = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Search by roll no or name...",
        }),
    )
