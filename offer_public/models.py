from django.db import models


class Category(models.Model):
    """Kategorie szkoleń."""
    publish = models.BooleanField('Publikuj', default=True)
    order = models.IntegerField('Kolejność', default=0)
    parent = models.ForeignKey(
        'self',
        verbose_name='Kategoria nadrzędna',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='children',
    )
    name = models.CharField('Nazwa', max_length=200)

    class Meta:
        verbose_name = 'Kategoria'
        verbose_name_plural = 'Kategorie'
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class Course(models.Model):
    """Szkolenie."""
    category = models.ForeignKey(
        Category,
        verbose_name='Kategoria',
        on_delete=models.CASCADE,
        related_name='courses',
    )
    publish = models.BooleanField('Publikuj', default=True)
    order = models.IntegerField('Kolejność', default=0)
    hours = models.PositiveIntegerField('Liczba godzin', default=0)
    number = models.CharField('Numer', max_length=50, blank=True)
    price = models.DecimalField('Cena', max_digits=8, decimal_places=2, default=0)
    title = models.CharField('Tytuł', max_length=200)
    description = models.TextField('Opis', blank=True)

    class Meta:
        verbose_name = 'Szkolenie'
        verbose_name_plural = 'Szkolenia'
        ordering = ['order', 'title']

    def __str__(self):
        return self.title
