# MedCare Senes

App de cuidado e autonomia para idosos — conecta Idoso, Cuidador, Médico, Personal/Fisioterapeuta e Nutricionista.

Stack: **Python em tudo**.
- **Backend:** FastAPI + SQLAlchemy + PostgreSQL (SQLite local) — igual ao padrão do SGM.
- **Frontend mobile/web:** [Flet](https://flet.dev) — você escreve só Python e ele gera um app Flutter real (Android, iOS e Web a partir do mesmo código).

---

## Estrutura

```
medcare-senes/
├── backend/
│   ├── app/
│   │   ├── main.py          # ponto de entrada da API
│   │   ├── database.py      # conexão com o banco (Postgres/SQLite)
│   │   ├── models.py        # entidades da Seção 7 do spec
│   │   ├── schemas.py       # validação de entrada/saída (Pydantic)
│   │   ├── security.py      # hash de senha + JWT
│   │   ├── deps.py          # dependência de usuário autenticado
│   │   └── routers/
│   │       ├── auth.py      # cadastro e login (com campos dinâmicos por modalidade)
│   │       └── idoso.py     # medicamentos, histórico, médicos disponíveis
│   ├── requirements.txt
│   └── .env.example
└── frontend/
    ├── main.py               # roteamento entre telas
    ├── theme.py              # design system (cores, fontes grandes, botões acessíveis)
    ├── api_client.py         # chamadas HTTP para o backend
    ├── session.py            # guarda o token/login na memória do app
    ├── screens/
    │   ├── landing.py        # Tela Inicial
    │   ├── login.py          # Tela de Login
    │   ├── cadastro.py       # Tela de Cadastro (campos mudam por modalidade)
    │   ├── idoso_home.py     # Tela Principal do Idoso
    │   ├── idoso_medicamentos.py
    │   ├── idoso_historico.py
    │   └── idoso_agendar.py  # Escolha do Médico
    ├── requirements.txt
    └── .env.example
```

---

## O que já está pronto e testado

- ✅ Modelo de dados completo (todas as entidades da Seção 7: Usuario, Idoso, Profissional, Consulta, Diagnostico, Medicamento, PlanoAlimentar, PlanoExercicios, Desempenho, Receita, Mensagem, Documento).
- ✅ Cadastro com campos dinâmicos por modalidade (idoso pede data de nascimento; médico/nutricionista/personal pedem registro profissional e especialidade).
- ✅ Login com JWT.
- ✅ Tela Inicial → Cadastro/Login → Tela Principal do Idoso, totalmente navegável.
- ✅ Tela Principal do Idoso com os 3 botões do spec (Agendar Consulta, Medicamentos, Visualizar Histórico) + Contatar Equipe/Abrir Chamada.
- ✅ Telas de Medicamentos, Histórico e Escolha do Médico já buscando dados reais do backend.
- ✅ Design system aplicado: paleta `#008000` / `#98FB98` / `#000000`, fontes grandes (18–30px), botões com 64px de altura, alto contraste.
- ✅ Testado de ponta a ponta (cadastro → login → rotas autenticadas) via curl, sem erros.

## O que falta (próximos passos, fora do escopo desta primeira entrega)

- Telas principais de Cuidador, Médico, Personal e Nutricionista (o backend já modela tudo, faltam só as telas Flet).
- Upload/visualização de PDFs (receitas, diagnósticos, planos).
- Lembretes de medicação via notificação push.
- Mensagens entre usuários (modelo `Mensagem` já existe no banco).
- Tela "Esqueci a senha" (hoje é só um link, sem fluxo de recuperação).
- Vínculo Cuidador↔Idoso pela interface (o banco já suporta).

---

## Requisitos

- **Python:** 3.14+ (testado em 3.14.4)
- **Backend:** FastAPI 0.104+, SQLAlchemy 2.0+, psycopg 3.1+ (compatível com PostgreSQL via SQLAlchemy)
- **Frontend:** Flet 0.24+, httpx 0.27+

Todas as dependências estão em `requirements.txt` com versões compatíveis.

---

## Como rodar localmente

### 1. Backend

**No PowerShell:**
```powershell
cd backend
& '.\venv\Scripts\python.exe' -m pip install -r requirements.txt
& '.\venv\Scripts\python.exe' -m uvicorn app.main:app --reload --port 8123
```

**No cmd.exe:**
```cmd
cd backend
venv\Scripts\python -m pip install -r requirements.txt
venv\Scripts\python -m uvicorn app.main:app --reload --port 8123
```

A API sobe em `http://localhost:8123`. Documentação automática em `http://localhost:8123/docs`.

### 2. Frontend (Flet)

Em outro terminal:

**No PowerShell:**
```powershell
cd frontend
& '.\venv\Scripts\python.exe' -m pip install -r requirements.txt
& '.\venv\Scripts\python.exe' main.py
```

**No cmd.exe:**
```cmd
cd frontend
venv\Scripts\python -m pip install -r requirements.txt
venv\Scripts\python main.py
```

Para testar como app **web** no navegador:

**PowerShell:**
```powershell
& '.\venv\Scripts\flet.exe' run --web main.py
```

**cmd.exe:**
```cmd
venv\Scripts\flet run --web main.py
```

---

## Como gerar o app de celular (APK / IPA)

O Flet compila seu código Python em um app Flutter de verdade:

**No PowerShell:**
```powershell
cd frontend
& '.\venv\Scripts\flet.exe' build apk
```

**No cmd.exe:**
```cmd
cd frontend
venv\Scripts\flet build apk
```

O `.apk` gerado fica em `frontend/build/apk/` — pode instalar direto num Android pra testar.

---

## Como publicar (deploy)

**Backend → Railway** (igual ao SGM):
1. Suba a pasta `backend/` como um novo serviço no Railway.
2. Adicione o plugin **PostgreSQL** ao projeto — o Railway gera o `DATABASE_URL` automaticamente.
3. Defina a variável `SECRET_KEY` com um valor aleatório forte.
4. Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

**Frontend → duas opções:**
- **Web:** suba `frontend/` como outro serviço no Railway, definindo `API_BASE_URL` apontando para a URL do backend. Start command: `flet run --web main.py --port $PORT`.
- **Mobile:** gere o `.apk`/`.ipa` localmente (comando acima) e distribua direto ou publique nas lojas.

---

## Identidade visual (Seção 3 do spec)

| Cor | Hex | Uso |
|---|---|---|
| Verde | `#008000` | Botões principais, marca |
| Verde claro | `#98FB98` | Fundo das telas |
| Preto | `#000000` | Texto de alto contraste |

Acessibilidade aplicada em todo o perfil Idoso (Seção 4): fontes 18–30px, botões de 64px de altura, alto contraste, navegação em poucos cliques.
