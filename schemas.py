from pydantic import BaseModel

class UsuarioCreate(BaseModel):
    nome: str
    email: str
    senha: str

class UsuarioResponse(BaseModel):
    id: int
    nome: str
    email: str
    senha:str
    ativo:bool

    class Config:
        orm_mode = True


class LivroCreate(BaseModel):
    titulo:str
    qtd_paginas:int
    dono: int

class LivroResponse(BaseModel):
    id: int
    titulo:str
    qtd_paginas:int
    dono: int

    class Config:
        orm_mode = True