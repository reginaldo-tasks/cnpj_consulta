from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import ConsultaCNPJ
from .serializers import ConsultaCNPJSerializer, ConsultaRequestSerializer
from .services import consultar_no_agente, registrar_consulta


@api_view(["GET"])
def health(request):
    return Response({"ok": True, "servico": "backend-drf"})


@api_view(["GET"])
def historico(request):
    consultas = ConsultaCNPJ.objects.all()[:20]
    return Response(ConsultaCNPJSerializer(consultas, many=True).data)


@api_view(["POST"])
def consultar_cnpj(request):
    serializer = ConsultaRequestSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    cnpj = serializer.validated_data["cnpj"]
    resposta = consultar_no_agente(cnpj)
    consulta = registrar_consulta(cnpj, resposta)
    http_status = status.HTTP_200_OK if resposta.get("ok") else status.HTTP_502_BAD_GATEWAY

    return Response(ConsultaCNPJSerializer(consulta).data, status=http_status)
