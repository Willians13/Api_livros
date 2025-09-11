from fastapi import FastAPI,HTTPException, Depends
from sqlalchemy.orm import Session

import models
import schemas
from database import Session as SessionLocal


app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/usuarios/", response_model=list[schemas.UsuarioResponse] ,tags=["Usuarios"])
def listar_usuarios(db: Session = Depends(get_db)):
    usuarios = db.query(models.Usuario).all()
    return usuarios

@app.post("/usuarios/", response_model=schemas.UsuarioResponse, tags=["Usuarios"])
def criar_usuario(usuario:schemas.UsuarioCreate, db:Session= Depends(get_db)):
    novo_usuario = models.Usuario(
        nome = usuario.nome,
        email=usuario.email,
        senha=usuario.senha
    )
    db.add(novo_usuario)
    db.commit()
    db.refresh(novo_usuario)
    return novo_usuario

@app.put("/usuarios/{usuarios_id}",response_model=schemas.UsuarioResponse, tags=["Usuarios"])
def atualizar_usuario(usuario_id: int, usuario:schemas.UsuarioCreate, db:Session = Depends(get_db)):
    usuario_atualizado = db.query(models.Usuario).filter(models.Usuario.id == usuario_id).first()
    if not usuario_atualizado:
        raise HTTPException(status_code=404, detail=f"Usuario {usuario_id} não encontrado")
    usuario_atualizado.nome = usuario.nome
    usuario_atualizado.email = usuario.email
    usuario_atualizado.senha = usuario.senha
    db.commit()
    db.refresh(usuario_atualizado)
    return usuario_atualizado

@app.delete("/usuarios/{usuario_id}",response_model=schemas.UsuarioResponse, tags=["Usuarios"])
def apagar_usuario(usuario_id:int, db: Session=Depends(get_db)):
    usuario_apagado = db.query(models.Usuario).filter(models.Usuario.id == usuario_id).first()
    if not usuario_apagado:
        raise HTTPException(status_code=404, detail=f"Usuario {usuario_id} não encontrado")
    db.delete(usuario_apagado)
    db.commit()

    return usuario_apagado


@app.get("/livros",response_model=list[schemas.LivroResponse], tags=["Livros"])
def ver_livros(db:Session=Depends(get_db)):
    livros = db.query(models.Livro).all()
    return livros

@app.post("/livros", response_model=schemas.LivroResponse, tags=["Livros"])
def criar_livro(livro:schemas.LivroCreate, db:Session=Depends(get_db)):
    novo_livro = models.Livro(
        titulo = livro.titulo,
        qtd_paginas = livro.qtd_paginas,
        dono= livro.dono
    )
    db.add(novo_livro)
    db.commit()
    db.refresh(novo_livro)
    return novo_livro

@app.get("/livros/{livro_id}", response_model=schemas.LivroResponse,tags=["Livros"])
def ver_livro_especifico(livro_id:int, db:Session=Depends(get_db)):
    livro = db.query(models.Livro).filter(models.Livro.id == livro_id).first()
    if not livro:
        raise HTTPException(status_code=404, detail=f"Livro {livro_id} não existe")
    return livro


@app.put("/livros/{livro_id}", response_model=schemas.LivroResponse, tags=["Livros"])
def atualizar_livro(livro_id:int, livro:schemas.LivroCreate,db:Session=Depends(get_db)):
    livro_atualizado = db.query(models.Livro).filter(models.Livro.id == livro_id).first()
    if not livro_atualizado:
        raise HTTPException(status_code=404, detail=f"Livro {livro_id} não existe")
    livro_atualizado.titulo = livro.titulo
    livro_atualizado.qtd_paginas = livro.qtd_paginas
    livro_atualizado.dono = livro.dono
    db.commit()
    db.refresh(livro_atualizado)
    return livro_atualizado

@app.delete("/livros/{livro_id}", response_model=schemas.LivroResponse, tags=["Livros"])
def apagar_livros(livro_id:int, db:Session=Depends(get_db)):
    livro_apagado = db.query(models.Livro).filter(models.Livro.id == livro_id).first()
    if not livro_apagado:
        raise HTTPException(status_code=404, detail=f"Livro {livro_id} não encontrado")
    db.delete(livro_apagado)
    db.commit()
    return livro_apagado