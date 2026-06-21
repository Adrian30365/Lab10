from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # Aplikacje
    path('offer-mng/', include('offer_panel.urls')),
    path('offer/', include('offer_public.urls')),
    path('register/', include('register.urls')),

    # Endpointy API (adresy zgodne z instrukcją, bez prefiksu)
    path('', include('api.urls')),
]
