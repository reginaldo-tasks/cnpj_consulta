from rest_framework import serializers

from .models import ConsultaCNPJ
from .services import normalizar_cnpj, validar_cnpj


class ConsultaCNPJSerializer(serializers.ModelSerializer):
    class Meta:
        model = ConsultaCNPJ
        fields = [
            "id",
            "cnpj",
            "razao_social",
            "nome_fantasia",
            "status",
            "raw_response",
            "erro",
            "criado_em",
        ]


class ConsultaRequestSerializer(serializers.Serializer):
    cnpj = serializers.CharField(max_length=18)

    def validate_cnpj(self, value):
        cnpj = normalizar_cnpj(value)
        if not validar_cnpj(cnpj):
            raise serializers.ValidationError("Informe um CNPJ valido com 14 digitos.")
        return cnpj
