from django.contrib import admin
from .models import Categoria, Unidade, Sala, Status, Bem

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome')

@admin.register(Status)
class StatusAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome')

@admin.register(Unidade)
class UnidadeAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'endereco')   

@admin.register(Bem)
class BemAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'tombo', 'unidade', 'sala', 'status', 'criado_em', 'atualizado_em')
    list_filter = ('unidade', 'status')
    search_fields = ('nome', 'tombo')

@admin.register(Sala)
class SalaAdmin(admin.ModelAdmin): 
    list_display = ("id", "nome", "unidade")
    list_filter = ("unidade",)

