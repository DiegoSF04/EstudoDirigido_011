
from django.contrib import admin
from .models import Sala

@admin.register(Sala)
class SalaAdmin(admin.ModelAdmin):
    search_fields = ['nome'] # Necessário para o autocomplete funcionar
