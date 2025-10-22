from django.contrib import admin
from .models import Attraction, Business, Preference

@admin.register(Preference)
class PreferenceAdmin(admin.ModelAdmin):
    list_display = ['name']

@admin.register(Attraction)
class AttractionAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'type_name']

@admin.register(Business)
class BusinessAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'type_name']
