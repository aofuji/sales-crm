from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional, List
from models import Role

# ===== Schemas de User =====
class UserBase(BaseModel):
    username: str
    email: EmailStr
    full_name: Optional[str] = None
    role: Role = Role.CLIENTE

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None
    role: Optional[Role] = None
    is_active: Optional[bool] = None

class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# ===== Schemas de Cliente =====
class ClienteBase(BaseModel):
    nome: str
    email: EmailStr
    telefone: Optional[str] = None
    empresa: Optional[str] = None
    endereco: Optional[str] = None
    cidade: Optional[str] = None
    estado: Optional[str] = None
    cep: Optional[str] = None

class ClienteCreate(ClienteBase):
    pass

class ClienteUpdate(BaseModel):
    nome: Optional[str] = None
    email: Optional[EmailStr] = None
    telefone: Optional[str] = None
    empresa: Optional[str] = None
    endereco: Optional[str] = None
    cidade: Optional[str] = None
    estado: Optional[str] = None
    cep: Optional[str] = None

class ClienteResponse(ClienteBase):
    id: int
    usuario_id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# ===== Schemas de Venda =====
class VendaBase(BaseModel):
    cliente_id: int
    descricao: str
    valor: int  # em centavos

class VendaCreate(VendaBase):
    pass

class VendaUpdate(BaseModel):
    descricao: Optional[str] = None
    valor: Optional[int] = None
    status: Optional[str] = None

class VendaResponse(VendaBase):
    id: int
    usuario_id: int
    status: str
    data_venda: datetime
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# ===== Auth Schemas =====
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None
    scopes: list[str] = []
