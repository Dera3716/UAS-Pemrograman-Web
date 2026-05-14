from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        ordering = ['name']
        verbose_name = 'Kategori'
        verbose_name_plural = 'Kategori'

    def __str__(self):
        return self.name

class Cafe(models.Model):
    STATUS_CHOICES = (
        ('open', 'Open'),
        ('close', 'Close'),
    )

    name = models.CharField(max_length=150)

    description = models.TextField(blank=True, null=True)

    address = models.TextField()

    latitude = models.DecimalField(
        max_digits=9,
        decimal_places=6
    )

    longitude = models.DecimalField(
        max_digits=9,
        decimal_places=6
    )

    image = models.ImageField(
        upload_to='cafe/',
        blank=True,
        null=True
    )

    opening_hours = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    phone = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='open'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']
        verbose_name = 'Cafe'
        verbose_name_plural = 'Cafe'

    def __str__(self):
        return self.name