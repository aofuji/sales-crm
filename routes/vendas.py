from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from auth import get_current_active_user, check_role
from models import User, Venda, Cliente, Role
from schemas import VendaCreate, VendaResponse, VendaUpdate

router = APIRouter(prefix="/vendas", tags=["vendas"])

@router.post("/", response_model=VendaResponse, status_code=status.HTTP_201_CREATED)
async def criar_venda(
    venda_data: VendaCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(check_role([Role.ADMIN, Role.GERENTE, Role.VENDEDOR]))
):
    """
    Criar nova venda (requer role: admin, gerente ou vendedor)
    """
    # Verificar se cliente existe
    cliente = db.query(Cliente).filter(Cliente.id == venda_data.cliente_id).first()
    if not cliente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cliente não encontrado"
        )
    
    nova_venda = Venda(
        usuario_id=current_user.id,
        **venda_data.dict()
    )
    
    db.add(nova_venda)
    db.commit()
    db.refresh(nova_venda)
    return nova_venda

@router.get("/", response_model=List[VendaResponse])
async def listar_vendas(
    skip: int = 0,
    limit: int = 10,
    status_filter: str = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Listar vendas
    """
    query = db.query(Venda)
    
    # Usuários normais veem apenas suas vendas, admin vê todas
    if current_user.role != Role.ADMIN:
        query = query.filter(Venda.usuario_id == current_user.id)
    
    # Filtrar por status se fornecido
    if status_filter:
        query = query.filter(Venda.status == status_filter)
    
    vendas = query.offset(skip).limit(limit).all()
    return vendas

@router.get("/{venda_id}", response_model=VendaResponse)
async def obter_venda(
    venda_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Obter venda por ID
    """
    venda = db.query(Venda).filter(Venda.id == venda_id).first()
    
    if not venda:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Venda não encontrada"
        )
    
    # Verificar permissão
    if current_user.role != Role.ADMIN and venda.usuario_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    return venda

@router.put("/{venda_id}", response_model=VendaResponse)
async def atualizar_venda(
    venda_id: int,
    venda_data: VendaUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(check_role([Role.ADMIN, Role.GERENTE, Role.VENDEDOR]))
):
    """
    Atualizar venda (requer role: admin, gerente ou vendedor)
    """
    venda = db.query(Venda).filter(Venda.id == venda_id).first()
    
    if not venda:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Venda não encontrada"
        )
    
    # Verificar permissão
    if current_user.role != Role.ADMIN and venda.usuario_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    # Atualizar apenas campos fornecidos
    update_data = venda_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(venda, field, value)
    
    db.commit()
    db.refresh(venda)
    return venda

@router.delete("/{venda_id}", status_code=status.HTTP_204_NO_CONTENT)
async def deletar_venda(
    venda_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(check_role([Role.ADMIN, Role.GERENTE]))
):
    """
    Deletar venda (requer role: admin ou gerente)
    """
    venda = db.query(Venda).filter(Venda.id == venda_id).first()
    
    if not venda:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Venda não encontrada"
        )
    
    # Verificar permissão
    if current_user.role != Role.ADMIN and venda.usuario_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    db.delete(venda)
    db.commit()
    return None

@router.get("/stats/resumo", response_model=dict)
async def obter_resumo_vendas(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Obter resumo de vendas (total vendido, quantidade de vendas)
    """
    query = db.query(Venda)
    
    if current_user.role != Role.ADMIN:
        query = query.filter(Venda.usuario_id == current_user.id)
    
    total_vendas = query.count()
    total_valor = sum([v.valor for v in query.all()]) if query.all() else 0
    vendas_abertas = query.filter(Venda.status == "aberta").count()
    vendas_finalizadas = query.filter(Venda.status == "finalizada").count()
    
    return {
        "total_vendas": total_vendas,
        "total_valor": total_valor,
        "vendas_abertas": vendas_abertas,
        "vendas_finalizadas": vendas_finalizadas
    }
