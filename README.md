# Agno

Projeto Python simples contendo `Agent.py` para interação com apis.

**Descrição**
- Script de agente mínimo — ver `Agent.py` na raiz do projeto.

**Requisitos**
- Python 3.8 ou superior
- Dependências listadas em `requirements.txt`

**Início Rápido (Windows PowerShell)**

1. Crie e ative um ambiente virtual:

```powershell
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
```

2. Instale as dependências:

```powershell
pip install -r requirements.txt
```

3. Execute o agente:

```powershell
python .\\Agent.py
```

**Configuração do arquivo `.env`**

O arquivo `.env` é usado para armazenar variáveis de ambiente (chaves de API do Agente, api que ira receber a request, etc.) de forma local e segura.

1. Criar o arquivo

Na raiz do projeto, crie um arquivo chamado `.env` com as variáveis necessárias. Exemplo:

```
AI_API_KEY=suachaveaqui
API_URL=http://127.0.0.1:8000/api
```
