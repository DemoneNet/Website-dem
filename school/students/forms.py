from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'age', 'breed', 'sex', 'vaccination_status', 'adoption_status', 'description', 'photo', 'custom_photo']
        labels = {
            'name': 'Pet Name',
            'age': 'Age',
            'breed': 'Breed',
            'sex': 'Sex',
            'vaccination_status': 'Vaccination Status',
            'adoption_status': 'Adoption Status',
            'description': 'Description',
            'photo': 'Photo (choose from existing gallery)',
            'custom_photo': 'Upload New Photo',
        }


from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'password1', 'password2']
class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'password1', 'password2']