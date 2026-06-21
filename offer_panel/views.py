from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from offer_public.models import Category, Course
from .forms import CategoryForm, CourseForm


@login_required
def dashboard(request):
    return render(request, 'offer_panel/dashboard.html')


@login_required
def category_list(request):
    categories = Category.objects.all()
    return render(request, 'offer_panel/category_list.html', {'categories': categories})


@login_required
def course_list(request):
    courses = Course.objects.all()
    return render(request, 'offer_panel/course_list.html', {'courses': courses})


@login_required
def category_add(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('offer_panel:category_list')
    else:
        form = CategoryForm()
    return render(request, 'offer_panel/form.html', {'form': form, 'title': 'Dodaj kategorię'})


@login_required
def course_add(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('offer_panel:course_list')
    else:
        form = CourseForm()
    return render(request, 'offer_panel/form.html', {'form': form, 'title': 'Dodaj szkolenie'})
