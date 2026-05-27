from fastapi import APIRouter, HTTPException, Depends
from uuid import UUID
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.direccion import Direccion
from app.models.pedido import Pedido
from app.models.usuario import Usuario    
from app.schemas import DireccionCreate, DireccionResponse, DireccionUpdate

router= APIRouter(prefix="/direcciones", tags=["direcciones"])

@router.get("/", response_model=list[DireccionResponse], summary="listar u obtener direcciones")
def get_direcciones(db: Session= Depends(get_db)):
    return db. query(Direccion).all()

@router.get("/{id}", response_model= DireccionResponse, summary="sacar uno por ID")
def get_direccion(id: UUID, db: Session= Depends(get_db)):
    direccion= db.query(Direccion).filter(Direccion.id == id).first()
    if not direccion:
        raise HTTPException(status_code=404, detail="Direccion no encontrada")
    return direccion

@router.post("/", response_model= DireccionResponse, summary= "crea uno nuevo")
def create_direccion(direccion: DireccionCreate, db:Session= Depends(get_db)):

    usuario = db.query(Usuario).filter(Usuario.id == direccion.usuario_id).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="El usuario no existe :p")

    nuevo= Direccion(**direccion.model_dump())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

@router.put("/{id}", response_model= DireccionResponse, summary="actualizar informacion")
def update_direccion (id: UUID, datos: DireccionUpdate, db: Session = Depends(get_db)):
    direccion = db.query(Direccion).filter(Direccion.id == id).first()
    if not direccion:
        raise HTTPException(status_code=404, detail="Direccion no encontrada")
    for key, value in datos.model_dump(exclude_none=True).items():
        setattr(direccion, key, value)
    db.commit()
    db.refresh(direccion)
    return direccion

@router.delete("/{id}", summary="proceed")
def delete_direccion(id: UUID, db: Session = Depends(get_db)):
    direccion = db.query(Direccion).filter(Direccion.id == id).first()
    if not direccion:
        raise HTTPException(status_code=404, detail="pero nadie vino...")
    
    pedido = db.query(Pedido).filter(Pedido.direccion_id == id).first()
    if pedido:
        raise HTTPException(status_code=400, detail="No puedes eliminar esta dirección porque tiene pedidos asociados")
    
    db.delete(direccion)
    db.commit()
    return {"mensaje": "Dirección eliminada"}