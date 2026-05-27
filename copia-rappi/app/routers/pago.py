from fastapi import APIRouter, HTTPException, Depends
from uuid import UUID
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.detalle_pedido import DetallePedido
from app.models.pedido import Pedido
from app.models.usuario import Usuario
from app.schemas import DetallePedidoResponse, DetallePedidoCreate, DetallePedidoUpdate

router = APIRouter(prefix="/detalle-pedido", tags=["detalle_pedido"])


@router.get("/", response_model=list[DetallePedidoResponse], summary="Listar todos los detalles")
def get_detalles(db: Session = Depends(get_db)):
    return db.query(DetallePedido).all()


@router.get("/{id}", response_model=DetallePedidoResponse, summary="Obtener detalle por ID")
def get_detalle(id: UUID, db: Session = Depends(get_db)):
    detalle = db.query(DetallePedido).filter(DetallePedido.id == id).first()
    if not detalle:
        raise HTTPException(status_code=404, detail="Detalle no encontrado")
    return detalle


@router.post("/", response_model=DetallePedidoResponse, summary="Crear un nuevo detalle")
def create_detalle(detalle: DetallePedidoCreate, db: Session = Depends(get_db)):
    pedido = db.query(Pedido).filter(Pedido.id == detalle.pedido_id).first()
    if not pedido:
        raise HTTPException(status_code=404, detail="El pedido asociado no existe")

    nuevo = DetallePedido(**detalle.model_dump())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo


@router.put("/{id}", response_model=DetallePedidoResponse, summary="Actualizar detalle")
def update_detalle(id: UUID, datos: DetallePedidoUpdate, db: Session = Depends(get_db)):
    detalle = db.query(DetallePedido).filter(DetallePedido.id == id).first()
    if not detalle:
        raise HTTPException(status_code=404, detail="Detalle no encontrado")

    for key, value in datos.model_dump(exclude_none=True).items():
        setattr(detalle, key, value)

    db.commit()
    db.refresh(detalle)
    return detalle


@router.delete("/{id}", summary="Eliminar detalle")
def delete_detalle(id: UUID, db: Session = Depends(get_db)):
    detalle = db.query(DetallePedido).filter(DetallePedido.id == id).first()
    if not detalle:
        raise HTTPException(status_code=404, detail="Detalle no encontrado")

    db.delete(detalle)
    db.commit()
    return {"mensaje": "Detalle eliminado"}