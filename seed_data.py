#!/usr/bin/env python3
"""
Script para popular o banco de dados com usuários de teste
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from config import settings
from models import User, Role
from auth import get_password_hash
import sys

def setup_test_data():
    """Cria dados de teste no banco"""
    
    # Conectar ao banco
    engine = create_engine(settings.DATABASE_URL)
    SessionLocal = sessionmaker(bind=engine)
    db = SessionLocal()
    
    try:
        # Verificar se usuário teste já existe
        test_user = db.query(User).filter(User.username == "teste").first()
        if test_user:
            print("Usuário 'teste' já existe no banco de dados!")
            return
        
        # Criar usuário admin
        admin_user = User(
            username="admin",
            email="admin@crm.local",
            full_name="Administrador",
            hashed_password=get_password_hash("admin123"),
            role=Role.ADMIN,
            is_active=True
        )
        
        # Criar usuário teste (vendedor)
        test_user = User(
            username="teste",
            email="teste@crm.local",
            full_name="Usuário Teste",
            hashed_password=get_password_hash("teste123"),
            role=Role.VENDEDOR,
            is_active=True
        )
        
        # Criar usuário gerente
        gerente_user = User(
            username="gerente",
            email="gerente@crm.local",
            full_name="Gerente",
            hashed_password=get_password_hash("gerente123"),
            role=Role.GERENTE,
            is_active=True
        )
        
        # Criar usuário cliente
        cliente_user = User(
            username="cliente",
            email="cliente@crm.local",
            full_name="Cliente Teste",
            hashed_password=get_password_hash("cliente123"),
            role=Role.CLIENTE,
            is_active=True
        )
        
        # Adicionar usuários ao banco
        db.add(admin_user)
        db.add(test_user)
        db.add(gerente_user)
        db.add(cliente_user)
        db.commit()
        
        print("✓ Usuários de teste criados com sucesso!")
        print("")
        print("Credenciais de acesso:")
        print("  Admin:")
        print("    username: admin")
        print("    password: admin123")
        print("")
        print("  Teste (Vendedor):")
        print("    username: teste")
        print("    password: teste123")
        print("")
        print("  Gerente:")
        print("    username: gerente")
        print("    password: gerente123")
        print("")
        print("  Cliente:")
        print("    username: cliente")
        print("    password: cliente123")
        
    except Exception as e:
        print(f"Erro ao criar dados de teste: {e}")
        sys.exit(1)
    finally:
        db.close()

if __name__ == "__main__":
    setup_test_data()
