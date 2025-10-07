from django.contrib import admin
from .models import CardOne


@admin.register(CardOne)
class CardOneAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'description', 'image']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)