from django.db import models
from offer_public.models import Course


class Registration(models.Model):
    """Rejestracja uczestnika na szkolenie."""

    STATUS_CHOICES = [
        ('new', 'Nowe'),
        ('confirmed', 'Potwierdzone'),
        ('cancelled', 'Anulowane'),
    ]

    course = models.ForeignKey(
        Course,
        verbose_name='Szkolenie',
        on_delete=models.CASCADE,
        related_name='registrations',
    )
    gdpr_consent = models.BooleanField('Zgoda RODO', default=False)
    status = models.CharField('Status', max_length=20, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField('Data i godzina rejestracji', auto_now_add=True)
    first_name = models.CharField('Imię', max_length=100)
    last_name = models.CharField('Nazwisko', max_length=100)
    phone = models.CharField('Telefon', max_length=30, blank=True)
    email = models.EmailField('Email')

    class Meta:
        verbose_name = 'Rejestracja'
        verbose_name_plural = 'Rejestracje'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.first_name} {self.last_name} -> {self.course.title}'
