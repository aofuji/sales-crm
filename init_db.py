#!/usr/bin/env python3
"""
Script para criar as tabelas no banco de dados
"""

from sqlalchemy import create_engine, text
from config import settings
from models import User, Cliente, Venda, Base

def create_tables():
    """Cria todas as tabelas no banco"""
    print("Criando tabelas no banco de dados...")
    
    # Criar engine do banco
    engine = create_engine(settings.DATABASE_URL, echo=False)
    
    # Criar todas as tabelas
    Base.metadata.create_all(bind=engine)
    
    # Verificar tabelas criadas
    with engine.connect() as conn:
        result = conn.execute(text("SELECT table_name FROM information_schema.tables WHERE table_schema='public'"))
        tables = [row[0] for row in result]
        print(f"✓ Tabelas criadas com sucesso: {tables}")

if __name__ == "__main__":
    create_tables()
