from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from auth import get_current_active_user, check_role
from models import User, Cliente, Role
from schemas import ClienteCreate, ClienteResponse, ClienteUpdate

router = APIRouter(prefix="/clientes", tags=["clientes"])

@router.post("/", response_model=ClienteResponse, status_code=status.HTTP_201_CREATED)
async def criar_cliente(
    cliente_data: ClienteCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(check_role([Role.ADMIN, Role.GERENTE, Role.VENDEDOR]))
):
    """
    Criar novo cliente (requer role: admin, gerente ou vendedor)
    """
    # Verificar se email já existe
    existing = db.query(Cliente).filter(Cliente.email == cliente_data.email).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    novo_cliente = Cliente(
        usuario_id=current_user.id,
        **cliente_data.dict()
    )
    
    db.add(novo_cliente)
    db.commit()
    db.refresh(novo_cliente)
    return novo_cliente

@router.get("/", response_model=List[ClienteResponse])
async def listar_clientes(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Listar clientes
    """
    # Usuários normais veem apenas seus clientes, admin vê todos
    if current_user.role == Role.ADMIN:
        clientes = db.query(Cliente).offset(skip).limit(limit).all()
    else:
        clientes = db.query(Cliente).filter(
            Cliente.usuario_id == current_user.id
        ).offset(skip).limit(limit).all()
    
    return clientes

@router.get("/{cliente_id}", response_model=ClienteResponse)
async def obter_cliente(
    cliente_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Obter cliente por ID
    """
    cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
    
    if not cliente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cliente não encontrado"
        )
    
    # Verificar permissão
    if current_user.role != Role.ADMIN and cliente.usuario_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    return cliente

@router.put("/{cliente_id}", response_model=ClienteResponse)
async def atualizar_cliente(
    cliente_id: int,
    cliente_data: ClienteUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(check_role([Role.ADMIN, Role.GERENTE, Role.VENDEDOR]))
):
    """
    Atualizar cliente (requer role: admin, gerente ou vendedor)
    """
    cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
    
    if not cliente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cliente não encontrado"
        )
    
    # Verificar permissão
    if current_user.role != Role.ADMIN and cliente.usuario_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    # Atualizar apenas campos fornecidos
    update_data = cliente_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(cliente, field, value)
    
    db.commit()
    db.refresh(cliente)
    return cliente

@router.delete("/{cliente_id}", status_code=status.HTTP_204_NO_CONTENT)
async def deletar_cliente(
    cliente_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(check_role([Role.ADMIN, Role.GERENTE]))
):
    """
    Deletar cliente (requer role: admin ou gerente)
    """
    cliente = db.query(Cliente).filter(Cliente.id == cliente_id).first()
    
    if not cliente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cliente não encontrado"
        )
    
    # Verificar permissão
    if current_user.role != Role.ADMIN and cliente.usuario_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    db.delete(cliente)
    db.commit()
    return None
