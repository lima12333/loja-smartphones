from django.contrib import admin
from .models import Smartphone


@admin.register(Smartphone)
class SmartphoneAdmin(admin.ModelAdmin):
    list_display = ("marca", "modelo", "preco", "armazenamento", "destaque")
    list_filter = ("marca", "destaque")
    search_fields = ("marca", "modelo", "descricao")
    prepopulated_fields = {"slug": ("modelo",)}
