import os
import json
from django.conf import settings
from django.http import JsonResponse, HttpResponse, Http404
from offer_public.models import Course
from register.models import Registration
from .models import MessageTemplate


# /formTemplates — odczyt JSON z pliku
def form_templates(request):
    path = os.path.join(settings.BASE_DIR, 'api', 'form_templates.json')
    with open(path, encoding='utf-8') as f:
        data = json.load(f)
    return JsonResponse(data)


# /messageTemplates — odczyt HTML z tabeli BD
def message_templates(request):
    name = request.GET.get('name', 'default')
    try:
        tpl = MessageTemplate.objects.get(name=name)
    except MessageTemplate.DoesNotExist:
        return HttpResponse('<p>Brak szablonu.</p>', content_type='text/html')
    return HttpResponse(tpl.content, content_type='text/html')


# /categories — JSON zapisany na stałe w funkcji widoku
def categories(request):
    data = [
        {"id": 1, "name": "Zarządzanie oświatą"},
        {"id": 2, "name": "Edukacja informatyczna i techniczna"},
        {"id": 3, "name": "Psychoedukacja i wychowanie"},
    ]
    return JsonResponse(data, safe=False)


# /courses — JSON z BD + obsługa QuerySet (Lab 29)
def courses(request):
    qs = Course.objects.all()

    # FILTROWANIE (2 pkt) — po kategorii: ?category=1
    category = request.GET.get('category')
    if category:
        qs = qs.filter(category_id=category)

    # DOPASOWANIE DO WZORCA (2 pkt) — po tytule: ?q=python
    q = request.GET.get('q')
    if q:
        qs = qs.filter(title__icontains=q)

    # SORTOWANIE (2 pkt) — ?sort=price lub ?sort=-price
    sort = request.GET.get('sort')
    if sort in ['price', '-price', 'title', '-title', 'hours', '-hours']:
        qs = qs.order_by(sort)

    # OGRANICZANIE LICZBY REKORDÓW (2 pkt) — ?limit=5
    limit = request.GET.get('limit')
    if limit and limit.isdigit():
        qs = qs[:int(limit)]

    # POBIERANIE REKORDÓW + serializacja (2 pkt)
    data = [
        {
            "id": c.id,
            "title": c.title,
            "category": c.category.name,
            "hours": c.hours,
            "price": float(c.price),
            "number": c.number,
        }
        for c in qs
    ]
    return JsonResponse(data, safe=False)


# /registers — lista osób, serializacja z BD
def registers(request):
    data = [
        {
            "id": r.id,
            "first_name": r.first_name,
            "last_name": r.last_name,
            "email": r.email,
            "course": r.course.title,
            "status": r.status,
            "created_at": r.created_at.isoformat(),
        }
        for r in Registration.objects.all()
    ]
    return JsonResponse(data, safe=False)


# /register/<id> — pojedyncza osoba
def register_detail(request, reg_id):
    try:
        r = Registration.objects.get(pk=reg_id)
    except Registration.DoesNotExist:
        raise Http404('Nie znaleziono rejestracji.')
    data = {
        "id": r.id,
        "first_name": r.first_name,
        "last_name": r.last_name,
        "email": r.email,
        "phone": r.phone,
        "course": r.course.title,
        "status": r.status,
        "gdpr_consent": r.gdpr_consent,
        "created_at": r.created_at.isoformat(),
    }
    return JsonResponse(data)
