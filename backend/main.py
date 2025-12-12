from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import Base, engine
from models import User, Cliente, Venda
from routes import auth, clientes, vendas, usuarios
from config import settings

# Criar as tabelas no banco de dados
Base.metadata.create_all(bind=engine)

# Criar aplicação FastAPI
app = FastAPI(
    title=settings.APP_NAME,
    description="API REST para sistema CRM simples com autenticação OAuth2 e roles de acesso",
    version="1.0.0"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registrar rotas
app.include_router(auth.router)
app.include_router(clientes.router)
app.include_router(vendas.router)
app.include_router(usuarios.router)

@app.get("/", tags=["root"])
async def root():
    """
    Endpoint raiz da API
    """
    return {
        "message": "Bem-vindo à API CRM",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }

@app.get("/health", tags=["health"])
async def health():
    """
    Verificar saúde da API
    """
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )
