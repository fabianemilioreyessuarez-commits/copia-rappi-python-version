from fastapi import APIRouter, HTTPException, Depends
from uuid import UUID
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.repartidor import Repartidor
from app.models.pedido import Pedido
from app.schemas import RepartidorCreate, RepartidorResponse, RepartidorUpdate

router= APIRouter(prefix="/repartidores", tags=["repartidores"])

@router.get("/", response_model=list[RepartidorResponse], summary="listar u obtener repartidores")
def get_repartidores(db: Session= Depends(get_db)):
    return db. query(Repartidor).all()

@router.get("/{id}", response_model= RepartidorResponse, summary="sacar uno por ID")
def get_repartidor(id: UUID, db: Session= Depends(get_db)):
    repartidor= db.query(Repartidor).filter(Repartidor.id == id).first()
    if not repartidor:
        raise HTTPException(status_code=404, detail="repartidor no encontrado")
    return repartidor

@router.post("/", response_model= RepartidorResponse, summary= "crea uno nuevo")
def create_repartidor(repartidor: RepartidorCreate, db:Session= Depends(get_db)):
    nuevo= Repartidor(**repartidor.model_dump())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

@router.put("/{id}", response_model= RepartidorResponse, summary="actualizar informacion")
def update_repartidor (id: UUID, datos: RepartidorUpdate, db: Session = Depends(get_db)):
    repartidor = db.query(Repartidor).filter(Repartidor.id == id).first()
    if not repartidor:
        raise HTTPException(status_code=404, detail="repartidor no encontrado")
    for key, value in datos.model_dump(exclude_none=True).items():
        setattr(repartidor, key, value)
    
    db.commit()
    db.refresh(repartidor)
    return repartidor

@router.delete("/{id}", summary="proceed")
def delete_repartidor(id: UUID, db: Session = Depends(get_db)):
    repartidor = db.query(Repartidor).filter(Repartidor.id == id).first()
    if not repartidor:
        raise HTTPException(status_code=404, detail="pero nadie vino...")
    
    pedido = db.query(Pedido).filter(Pedido.repartidor_id == id).first()
    if pedido:
        raise HTTPException(status_code=400, detail="Este repartidor tiene pedidos asociados")

    db.delete(repartidor)
    db.commit()
    return {"mensaje": "no queda nadie..."}
