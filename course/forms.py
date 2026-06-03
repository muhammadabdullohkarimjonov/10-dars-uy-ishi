from django import forms
from .models import Course,  Student

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = '__all__'

        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Kurs nomi',
                'class': 'form-control',
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
            }),
            'price': forms.NumberInput(attrs={
                'class': 'form-control',
            }),
        }

        labels = {
            'title': 'Kurs nomi',
            'description': 'Kurs haqida',
            'price': 'Narxi',
        }

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'

        widgets = {
            'full_name': forms.TextInput(attrs={
                'placeholder': 'F.I.O',
                'class': 'form-control',
            }),
            'age': forms.NumberInput(attrs={
                'class': 'form-control',
            }),
            'course': forms.Select(attrs={
                'class': 'form-control',
            }),
        }

        labels = {
            'full_name': 'To‘liq ism',
            'age': 'Yoshi',
            'course': 'Kurs',
        }