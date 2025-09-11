from sqlalchemy import Column,Integer, String, Boolean, ForeignKey
from database import Base

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True) 
    nome = Column(String)
    email = Column(String)
    senha = Column(String)
    ativo = Column(Boolean)

    def __init__(self, nome, email,senha, ativo = True):
        self.nome = nome
        self.email = email
        self.senha = senha
        self.ativo = ativo

class Livro(Base):
    __tablename__ = "livros"

    id = Column(Integer, primary_key=True)
    titulo = Column(String)
    qtd_paginas = Column(Integer)
    dono = Column(ForeignKey("usuarios.id"))

    def __init__(self,titulo, qtd_paginas, dono):
        self.titulo = titulo
        self.qtd_paginas = qtd_paginas
        self.dono = dono


from database import db, Base

Base.metadata.create_all(db)
