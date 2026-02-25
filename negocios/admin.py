from django.contrib import admin
from .models import Categoria, Empresa

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("nome",)}
    search_fields = ['nome']

@admin.register(Empresa)
class EmpresaAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("nome",)}
    list_display = ['nome', 'categoria', 'whatsapp']
    list_filter = ['categoria']
    search_fields = ['nome']
