# Sales CRM - Sistema de Gestão de Vendas com CRM

API REST em Python para um sistema CRM simples com autenticação OAuth2, banco de dados PostgreSQL e sistema de roles.

## Recursos

- ✅ Autenticação OAuth2 com JWT
- ✅ 4 Roles diferentes: Admin, Gerente, Vendedor, Cliente
- ✅ Banco de dados PostgreSQL
- ✅ CRUD para Clientes e Vendas
- ✅ Gerenciamento de Usuários
- ✅ Validação de permissões por role
- ✅ Documentação Swagger automática
- ✅ Docker support

## Roles e Permissões

| Ação | Admin | Gerente | Vendedor | Cliente |
|------|-------|---------|----------|---------|
| Criar Usuários | ✓ | ✗ | ✗ | ✗ |
| Listar Todos Usuários | ✓ | ✗ | ✗ | ✗ |
| Criar Clientes | ✓ | ✓ | ✓ | ✗ |
| Listar Clientes | ✓ | ✓ (seus) | ✓ (seus) | ✗ |
| Criar Vendas | ✓ | ✓ | ✓ | ✗ |
| Listar Vendas | ✓ (todas) | ✓ (suas) | ✓ (suas) | ✗ |
| Deletar Clientes | ✓ | ✓ (seus) | ✗ | ✗ |
| Deletar Vendas | ✓ | ✓ (suas) | ✗ | ✗ |

## Pré-requisitos

- PostgreSQL 12+ rodando localmente ou em Docker
- Python 3.8+

## Instalação Local

### 1. Clonar o repositório

```bash
git clone https://github.com/aofuji/sales-crm.git
cd sales-crm
```

### 2. Criar ambiente virtual e instalar dependências

```bash
python3 -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate
cd backend
pip install -r requirements.txt
```

### 3. Configurar variáveis de ambiente

Copie o arquivo `.env.example` para `.env` e ajuste as credenciais:

```bash
cp .env.example .env
```

Edite o `backend/.env` com suas credenciais PostgreSQL.

### 4. Criar as tabelas

Dentro da pasta backend:

```bash
cd backend
python3 init_db.py
```

### 5. Popular banco de dados com dados de teste

```bash
python3 seed_data.py
```

### 6. Executar a aplicação

```bash
python3 run.py
```

A API estará em **http://localhost:8000** 🚀

## Acessar a API

A API estará disponível em: **http://localhost:8000**

### Acessar Documentação

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

## Testando a API

### 1. Fazer Login

```bash
curl -X POST "http://localhost:8000/auth/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=teste&password=teste123"
```

Resposta:
```json
{
  "access_token": "eyJhbGc...",
  "token_type": "bearer"
}
```

### 2. Usar o Token

```bash
curl -X GET "http://localhost:8000/auth/me" \
  -H "Authorization: Bearer <seu_token_aqui>"
```

### 3. Criar um Cliente

```bash
curl -X POST "http://localhost:8000/clientes/" \
  -H "Authorization: Bearer <seu_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "João Silva",
    "email": "joao@example.com",
    "telefone": "11999999999",
    "empresa": "Tech Corp",
    "endereco": "Rua A, 123",
    "cidade": "São Paulo",
    "estado": "SP",
    "cep": "01234-567"
  }'
```

### 4. Criar uma Venda

```bash
curl -X POST "http://localhost:8000/vendas/" \
  -H "Authorization: Bearer <seu_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "cliente_id": 1,
    "descricao": "Serviço de consultoria",
    "valor": 50000
  }'
```

## Estrutura do Projeto

```
sales-crm/
├── backend/                 # Backend - API Python FastAPI
│   ├── main.py              # Aplicação principal
│   ├── config.py            # Configurações
│   ├── database.py          # Configuração do banco de dados
│   ├── models.py            # Modelos do banco de dados
│   ├── schemas.py           # Schemas Pydantic
│   ├── auth.py              # Lógica de autenticação e JWT
│   ├── init_db.py           # Script para criar tabelas
│   ├── seed_data.py         # Script para popular dados de teste
│   ├── run.py               # Script para rodar a API
│   ├── requirements.txt     # Dependências Python
│   ├── .env                 # Variáveis de ambiente (não commitar)
│   ├── .env.example         # Exemplo de variáveis de ambiente
│   └── routes/
│       ├── auth.py          # Rotas de autenticação
│       ├── clientes.py      # Rotas de clientes
│       ├── vendas.py        # Rotas de vendas
│       └── usuarios.py      # Rotas de usuários
├── frontend/                # Frontend (será criado)
├── .gitignore               # Git ignore
├── README.md                # Este arquivo
└── venv/                    # Ambiente virtual Python
```

## Credenciais Padrão

| Usuário | Senha | Role |
|---------|-------|------|
| admin | admin123 | Admin |
| teste | teste123 | Vendedor |
| gerente | gerente123 | Gerente |
| cliente | cliente123 | Cliente |

## Endpoints Principais

### Autenticação
- `POST /auth/token` - Login
- `POST /auth/register` - Registrar novo usuário
- `GET /auth/me` - Obter usuário autenticado

### Clientes
- `GET /clientes/` - Listar clientes
- `POST /clientes/` - Criar cliente
- `GET /clientes/{id}` - Obter cliente
- `PUT /clientes/{id}` - Atualizar cliente
- `DELETE /clientes/{id}` - Deletar cliente

### Vendas
- `GET /vendas/` - Listar vendas
- `POST /vendas/` - Criar venda
- `GET /vendas/{id}` - Obter venda
- `PUT /vendas/{id}` - Atualizar venda
- `DELETE /vendas/{id}` - Deletar venda
- `GET /vendas/stats/resumo` - Resumo de vendas

### Usuários
- `GET /usuarios/` - Listar usuários (admin)
- `POST /usuarios/` - Criar usuário (admin)
- `GET /usuarios/{id}` - Obter usuário
- `PUT /usuarios/{id}` - Atualizar usuário (admin)
- `DELETE /usuarios/{id}` - Deletar usuário (admin)

## Tratamento de Erros

A API retorna erros no seguinte formato:

```json
{
  "detail": "Mensagem de erro"
}
```

Códigos de status HTTP utilizados:
- `200` - OK
- `201` - Criado
- `400` - Requisição inválida
- `401` - Não autenticado
- `403` - Acesso negado (sem permissão)
- `404` - Recurso não encontrado
- `500` - Erro interno do servidor

## Segurança

- Senhas são criptografadas com bcrypt
- Tokens JWT com expiração
- Validação de permissões por role
- CORS habilitado para requisições cross-origin
- Validação de entrada com Pydantic

## Variáveis de Ambiente

Crie um arquivo `.env` com as seguintes variáveis:

```env
DATABASE_URL=postgresql://teste:teste123@localhost:5432/crm
SECRET_KEY=sua-chave-secreta-super-segura
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
APP_NAME=CRM API
DEBUG=True
```

## Desenvolvedor

Criado com FastAPI e SQLAlchemy

## Licença

MIT
