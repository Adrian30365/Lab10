from django.urls import path
from . import views

app_name = 'offer_panel'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('categ-lst/', views.category_list, name='category_list'),
    path('course-lst/', views.course_list, name='course_list'),
    path('categ-add/', views.category_add, name='category_add'),
    path('course-add/', views.course_add, name='course_add'),
]
