from django.db import models


class ConsultaCNPJ(models.Model):
    cnpj = models.CharField(max_length=14, db_index=True)
    razao_social = models.CharField(max_length=255, blank=True)
    nome_fantasia = models.CharField(max_length=255, blank=True)
    status = models.CharField(max_length=40, blank=True)
    raw_response = models.JSONField(default=dict, blank=True)
    erro = models.TextField(blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-criado_em"]

    def __str__(self):
        return f"{self.cnpj} - {self.razao_social or self.status}"
