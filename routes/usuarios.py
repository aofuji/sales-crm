from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from auth import get_current_active_user, check_role, create_user, get_user_by_username
from models import User, Role
from schemas import UserCreate, UserResponse, UserUpdate

router = APIRouter(prefix="/usuarios", tags=["usuarios"])

@router.get("/", response_model=List[UserResponse])
async def listar_usuarios(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user: User = Depends(check_role([Role.ADMIN]))
):
    """
    Listar todos os usuários (apenas admin)
    """
    usuarios = db.query(User).offset(skip).limit(limit).all()
    return usuarios

@router.get("/{usuario_id}", response_model=UserResponse)
async def obter_usuario(
    usuario_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Obter usuário por ID
    """
    usuario = db.query(User).filter(User.id == usuario_id).first()
    
    if not usuario:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuário não encontrado"
        )
    
    # Usuário só pode ver seus próprios dados, exceto admin
    if current_user.role != Role.ADMIN and current_user.id != usuario_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    return usuario

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def criar_usuario(
    usuario_data: UserCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(check_role([Role.ADMIN]))
):
    """
    Criar novo usuário (apenas admin)
    """
    # Verificar se usuário já existe
    existing = get_user_by_username(db, usuario_data.username)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already registered"
        )
    
    existing_email = db.query(User).filter(User.email == usuario_data.email).first()
    if existing_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    novo_usuario = create_user(
        db=db,
        username=usuario_data.username,
        email=usuario_data.email,
        password=usuario_data.password,
        full_name=usuario_data.full_name,
        role=usuario_data.role
    )
    
    return novo_usuario

@router.put("/{usuario_id}", response_model=UserResponse)
async def atualizar_usuario(
    usuario_id: int,
    usuario_data: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(check_role([Role.ADMIN]))
):
    """
    Atualizar usuário (apenas admin)
    """
    usuario = db.query(User).filter(User.id == usuario_id).first()
    
    if not usuario:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuário não encontrado"
        )
    
    # Atualizar apenas campos fornecidos
    update_data = usuario_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(usuario, field, value)
    
    db.commit()
    db.refresh(usuario)
    return usuario

@router.delete("/{usuario_id}", status_code=status.HTTP_204_NO_CONTENT)
async def deletar_usuario(
    usuario_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(check_role([Role.ADMIN]))
):
    """
    Deletar usuário (apenas admin)
    """
    usuario = db.query(User).filter(User.id == usuario_id).first()
    
    if not usuario:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuário não encontrado"
        )
    
    db.delete(usuario)
    db.commit()
    return None
