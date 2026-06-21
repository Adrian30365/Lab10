from django.shortcuts import render, get_object_or_404
from .models import Category, Course


def category_list(request):
    categories = Category.objects.filter(publish=True)
    return render(request, 'offer_public/category_list.html', {'categories': categories})


def course_list(request, category_id):
    category = get_object_or_404(Category, pk=category_id)
    courses = Course.objects.filter(category=category, publish=True)
    return render(request, 'offer_public/course_list.html', {
        'category': category,
        'courses': courses,
    })


def course_detail(request, category_id, course_id):
    course = get_object_or_404(Course, pk=course_id, category_id=category_id)
    return render(request, 'offer_public/course_detail.html', {'course': course})
