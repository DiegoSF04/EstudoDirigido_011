from django.contrib import admin
from .models import Bem

@admin.register(Bem)
class BemAdmin(admin.ModelAdmin):
    # O que aparece na lista de visualização
    list_display = ('nome', 'tombo', 'unidade', 'sala')
    
    # O que você pode digitar na barra de pesquisa
    search_fields = ('nome', 'tombo')
    
    # APENAS campos ForeignKey podem entrar aqui:
    autocomplete_fields = ['unidade', 'sala']