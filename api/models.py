from django.db import models


class MessageTemplate(models.Model):
    """Szablon treści (HTML) przechowywany w bazie danych."""
    name = models.CharField('Nazwa', max_length=100, unique=True)
    content = models.TextField('Treść HTML')

    class Meta:
        verbose_name = 'Szablon wiadomości'
        verbose_name_plural = 'Szablony wiadomości'

    def __str__(self):
        return self.name
