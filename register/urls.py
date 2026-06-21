from django.urls import path
from . import views

app_name = 'register'

urlpatterns = [
    # GET => formularz, POST => zapis do BD (endpoint /register "zapis" z instrukcji)
    path('', views.register, name='register'),
]
