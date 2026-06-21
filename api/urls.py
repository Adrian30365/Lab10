from django.urls import path
from . import views

urlpatterns = [
    path('formTemplates', views.form_templates, name='form_templates'),
    path('messageTemplates', views.message_templates, name='message_templates'),
    path('categories', views.categories, name='categories'),
    path('courses', views.courses, name='courses'),          # + QuerySet (Lab 29)
    path('registers', views.registers, name='registers'),
    path('register/<int:reg_id>', views.register_detail, name='register_detail'),
]
