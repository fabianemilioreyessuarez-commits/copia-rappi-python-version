from fastapi import APIRouter, HTTPException, Depends
from uuid import UUID
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.usuario import Usuario
from app.schemas import UsuarioCreate, UsuarioResponse, UsuarioUpdate

router= APIRouter(prefix="/usuarios", tags=["usuarios"])

@router.get("/", response_model=list[UsuarioResponse], summary="listar u obtener usuarios")
def get_usuarios(db: Session= Depends(get_db)):
    return db. query(Usuario).all()

@router.get("/{id}", response_model= UsuarioResponse, summary="sacar uno por ID")
def get_usuario(id: UUID, db: Session= Depends(get_db)):
    usuario= db.query(Usuario).filter(Usuario.id == id).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario

@router.post("/", response_model= UsuarioResponse, summary= "crea uno nuevo")
def create_usuario(usuario: UsuarioCreate, db:Session= Depends(get_db)):
    nuevo= Usuario(**usuario.model_dump(exclude_none=True))
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

@router.put("/{id}", response_model= UsuarioResponse, summary="actualizar informacion")
def update_usuario (id: UUID, datos: UsuarioUpdate, db: Session = Depends(get_db)):
    usuario = db.query(Usuario).filter(Usuario.id == id).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    for key, value in datos.model_dump().items():
        setattr(usuario, key, value)
    db.commit()
    db.refresh(usuario)
    return usuario

@router.delete("/{id}", summary="proceed")
def delete_usuario(id: UUID, db: Session = Depends(get_db)):
    usuario = db.query(Usuario).filter(Usuario.id == id).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="pero nadie vino...")
    
    pedido = db.query(Pedido).filter(Pedido.usuario_id == id).first()
    if pedido:
        raise HTTPException(status_code=400, detail="Este usuario tiene pedidos asociados")
    
    direccion = db.query(Direccion).filter(Direccion.usuario_id == id).first()
    if direccion:
        raise HTTPException(status_code=400, detail="Este usuario tiene direcciones asociadas")
    
    db.delete(usuario)
    db.commit()
    return {"mensaje": "no queda nadie..."}