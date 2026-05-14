from django.contrib import admin
from .models import Category, Cafe


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Cafe)
class CafeAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'status',
        'opening_hours',
        'phone',
        'created_at',
    )

    list_filter = (
        'status',
        'created_at',
    )

    search_fields = (
        'name',
        'address',
        'phone',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )

    fieldsets = (
        ('Informasi Cafe', {
            'fields': (
                'name',
                'description',
                'address',
                'image',
            )
        }),

        ('Lokasi', {
            'fields': (
                'latitude',
                'longitude',
            )
        }),

        ('Kontak & Operasional', {
            'fields': (
                'phone',
                'opening_hours',
                'status',
            )
        }),

        ('Waktu', {
            'fields': (
                'created_at',
                'updated_at',
            )
        }),
    )