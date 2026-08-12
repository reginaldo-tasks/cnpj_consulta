import ctypes
import json
import os
import re
from pathlib import Path


class ACBrConsultaCNPJError(RuntimeError):
    pass


class ACBrConsultaCNPJClient:
    def __init__(self, dll_path=None):
        base_dir = Path(__file__).resolve().parent
        acbr_dir = base_dir / "acbr"
        candidates = [
            dll_path,
            os.environ.get("ACBR_CONSULTA_CNPJ_DLL"),
            acbr_dir / "ACBrConsultaCNPJ64.dll",
            acbr_dir / "ACBrConsultaCNPJ.dll",
        ]
        self.dll_path = next((Path(path) for path in candidates if path and Path(path).exists()), None)
        self.lib = None

        if self.dll_path:
            self.lib = ctypes.CDLL(str(self.dll_path))
            self._configure_functions()

    def disponivel(self):
        return self.lib is not None

    def _configure_functions(self):
        self.lib.CNPJ_Inicializar.argtypes = [ctypes.c_char_p, ctypes.c_char_p]
        self.lib.CNPJ_Inicializar.restype = ctypes.c_int
        self.lib.CNPJ_Finalizar.restype = ctypes.c_int
        self.lib.CNPJ_UltimoRetorno.argtypes = [ctypes.c_char_p, ctypes.POINTER(ctypes.c_int)]
        self.lib.CNPJ_UltimoRetorno.restype = ctypes.c_int
        self.lib.CNPJ_Consultar.argtypes = [ctypes.c_char_p]
        self.lib.CNPJ_Consultar.restype = ctypes.c_int

    def consultar(self, cnpj):
        cnpj = re.sub(r"\D", "", cnpj or "")
        if not self.lib:
            return {
                "ok": False,
                "erro": "DLL da ACBrLib nao encontrada em agente/acbr.",
                "dados": {},
            }

        inicializacao = self.lib.CNPJ_Inicializar(b"", b"")
        if inicializacao != 0:
            return self._erro("Falha ao inicializar ACBrLib.")

        try:
            resultado = self.lib.CNPJ_Consultar(cnpj.encode("utf-8"))
            retorno = self._ultimo_retorno()
            if resultado != 0:
                return {"ok": False, "erro": retorno or "Falha na consulta ACBrLib.", "dados": {}}
            return {"ok": True, "erro": "", "dados": self._parse_retorno(retorno), "raw": retorno}
        finally:
            self.lib.CNPJ_Finalizar()

    def _ultimo_retorno(self):
        tamanho = ctypes.c_int(0)
        self.lib.CNPJ_UltimoRetorno(None, ctypes.byref(tamanho))
        buffer = ctypes.create_string_buffer(max(tamanho.value, 1))
        self.lib.CNPJ_UltimoRetorno(buffer, ctypes.byref(tamanho))
        return buffer.value.decode("utf-8", errors="replace")

    def _erro(self, mensagem):
        retorno = self._ultimo_retorno()
        return {"ok": False, "erro": retorno or mensagem, "dados": {}}

    def _parse_retorno(self, retorno):
        retorno = retorno.strip()
        if not retorno:
            return {}

        try:
            payload = json.loads(retorno)
            return self._normalizar_dados(payload)
        except json.JSONDecodeError:
            pass

        dados = {}
        for linha in retorno.splitlines():
            if "=" in linha:
                chave, valor = linha.split("=", 1)
                dados[chave.strip().lower()] = valor.strip()
        return self._normalizar_dados(dados)

    def _normalizar_dados(self, dados):
        return {
            "razao_social": self._pick(dados, "razao_social", "razao", "nome", "xnome"),
            "nome_fantasia": self._pick(dados, "nome_fantasia", "fantasia", "xfant"),
            "cnpj": self._pick(dados, "cnpj"),
            "situacao": self._pick(dados, "situacao", "status"),
            "logradouro": self._pick(dados, "logradouro", "endereco"),
            "municipio": self._pick(dados, "municipio", "cidade"),
            "uf": self._pick(dados, "uf"),
            "original": dados,
        }

    def _pick(self, dados, *nomes):
        normalizado = {str(chave).lower(): valor for chave, valor in dados.items()}
        for nome in nomes:
            if nome in normalizado:
                return normalizado[nome]
        return ""
