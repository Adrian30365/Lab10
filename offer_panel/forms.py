from django import forms
from offer_public.models import Category, Course


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'parent', 'order', 'publish']


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['title', 'category', 'number', 'hours', 'price', 'order', 'description', 'publish']
