# Consulta CNPJ

Aplicacao local para consulta de CNPJ usando:

- `backend`: Django REST Framework, regras de negocio e SQLite.
- `agente`: Python + ACBrLib Consulta CNPJ.
- `frontend`: Electron puro, com HTML/CSS/JavaScript local.

## Como rodar

1. Coloque `ACBrConsultaCNPJ64.dll` ou `ACBrConsultaCNPJ.dll` em `agente/acbr/`, junto com as dependencias da ACBrLib.
2. Inicie o agente:

```powershell
cd agente
python server.py
```

3. Inicie o backend:

```powershell
cd backend
python manage.py migrate
python manage.py runserver 127.0.0.1:8000
```

4. Inicie o frontend Electron:

```powershell
cd frontend
npm start
```

## Rotas

- `GET /api/health/`
- `GET /api/consultas/`
- `POST /api/consultas/cnpj/`
