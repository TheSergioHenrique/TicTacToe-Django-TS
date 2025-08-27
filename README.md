# Tic-Tac-Toe

Este é um projeto completo de jogo da velha, construído com um backend em Django e um frontend em React.

## Visão Geral

O projeto é estruturado como um monorepo, com duas pastas principais:
- `backend/`: Uma API RESTful feita com Django e Django REST Framework.
- `frontend/`: Uma aplicação de página única (SPA) feita com React, TypeScript e Vite.

## Funcionalidades

- Criação de um novo jogo.
- Realização de jogadas por parte dos jogadores 'X' e 'O'.
- Validação de jogadas no backend.
- Detecção automática de vitória, derrota ou empate.
- Interface reativa que atualiza em tempo real.

## Tech Stack

**Backend:**
- Python 3
- Django
- Django REST Framework (para a API)
- Django CORS Headers (para permitir a comunicação com o frontend)
- Python Dotenv (para gerenciar variáveis de ambiente)

**Frontend:**
- React
- TypeScript
- Vite (como ferramenta de build e servidor de desenvolvimento)
- CSS3 para estilização

## Estrutura do Projeto

```
/jogodavelha-teste/
├── backend/         # Projeto Django
│   ├── jogodavelha_api/ # App principal do jogo
│   ├── project_settings/  # Configurações do Django
│   ├── .env.example   # Exemplo de arquivo de ambiente
│   └── requirements.txt
├── frontend/        # Projeto React
│   ├── src/
│   │   ├── components/
│   │   ├── services/
│   │   └── types/
│   └── package.json
└── README.md
```

---

## Configuração e Instalação

### Pré-requisitos

- Python 3.8+
- Node.js 18+
- npm

### 1. Configuração do Backend

Primeiro, configure e inicie o servidor do backend.

```bash
# 1. Navegue até a pasta do backend
cd backend

# 2. Crie e ative um ambiente virtual (recomendado)
python -m venv venv
# No Windows:
venv\Scripts\activate
# No macOS/Linux:
# source venv/bin/activate

# 3. Instale as dependências do Python
pip install -r requirements.txt

# 4. Crie seu arquivo de ambiente a partir do exemplo
# No Windows (copy) ou macOS/Linux (cp)
copy .env.example .env

# 5. Gere uma nova SECRET_KEY e adicione ao arquivo .env
# Você pode usar um gerador online como https://djecrety.ir/
# Abra o arquivo .env e cole a chave em DJANGO_SECRET_KEY=

# 6. Aplique as migrações do banco de dados
python manage.py migrate

# 7. Inicie o servidor do Django
python manage.py runserver
```

O servidor do backend estará rodando em `http://127.0.0.1:8000`.

### 2. Configuração do Frontend

Com o backend rodando, abra um **novo terminal** e configure o frontend.

```bash
# 1. Navegue até a pasta do frontend
cd frontend

# 2. Instale as dependências do Node.js
npm install

# 3. Inicie o servidor de desenvolvimento do Vite
npm run dev
```

O servidor do frontend estará rodando em `http://localhost:5173` (ou outra porta, se a 5173 estiver em uso).
