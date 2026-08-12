from django.contrib import admin

from .models import ConsultaCNPJ


@admin.register(ConsultaCNPJ)
class ConsultaCNPJAdmin(admin.ModelAdmin):
    list_display = ("cnpj", "razao_social", "status", "criado_em")
    search_fields = ("cnpj", "razao_social", "nome_fantasia")
    list_filter = ("status", "criado_em")
