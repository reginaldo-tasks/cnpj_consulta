# Agente ACBr Consulta CNPJ

Coloque a DLL da ACBrLib em `agente/acbr/`, junto com as dependencias exigidas pelo ACBr.

Nomes procurados automaticamente:

- `ACBrConsultaCNPJ64.dll`
- `ACBrConsultaCNPJ.dll`

Para iniciar:

```powershell
python server.py
```

O agente sobe em `http://127.0.0.1:8765` e atende:

- `GET /health`
- `POST /consulta-cnpj` com `{"cnpj": "00000000000000"}`
