from django.urls import path
from . import views

app_name = 'offer_public'

urlpatterns = [
    path('', views.category_list, name='category_list'),
    path('<int:category_id>/', views.course_list, name='course_list'),
    path('<int:category_id>/course/<int:course_id>/', views.course_detail, name='course_detail'),
]
