import json
import re
import urllib.error
import urllib.request

from django.conf import settings

from .models import ConsultaCNPJ


def normalizar_cnpj(valor):
    return re.sub(r"\D", "", valor or "")


def validar_cnpj(cnpj):
    if len(cnpj) != 14 or cnpj == cnpj[0] * 14:
        return False

    pesos_primeiro = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    pesos_segundo = [6] + pesos_primeiro

    def digito(base, pesos):
        soma = sum(int(numero) * peso for numero, peso in zip(base, pesos))
        resto = soma % 11
        return "0" if resto < 2 else str(11 - resto)

    primeiro = digito(cnpj[:12], pesos_primeiro)
    segundo = digito(cnpj[:12] + primeiro, pesos_segundo)
    return cnpj[-2:] == primeiro + segundo


def consultar_no_agente(cnpj):
    url = f"{settings.ACBR_AGENT_BASE_URL}/consulta-cnpj"
    payload = json.dumps({"cnpj": cnpj}).encode("utf-8")
    request = urllib.request.Request(
        url,
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.URLError as exc:
        return {
            "ok": False,
            "erro": "Agente ACBr indisponivel. Inicie o agente antes de consultar.",
            "detalhes": str(exc),
        }


def registrar_consulta(cnpj, resposta):
    dados = resposta.get("dados") or {}
    consulta = ConsultaCNPJ.objects.create(
        cnpj=cnpj,
        razao_social=dados.get("razao_social", ""),
        nome_fantasia=dados.get("nome_fantasia", ""),
        status="sucesso" if resposta.get("ok") else "erro",
        raw_response=resposta,
        erro="" if resposta.get("ok") else resposta.get("erro", "Erro ao consultar CNPJ."),
    )
    return consulta
