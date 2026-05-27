from fastapi import APIRouter, HTTPException, Depends
from uuid import UUID
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.detalle_pedido import DetallePedido
from app.models.pedido import Pedido
from app.models.pago import Pago
from app.models.usuario import Usuario
from app.models.repartidor import Repartidor
from app.models.direccion import Direccion
from app.schemas import PedidoBase, PedidoResponse, PedidoCreate, PedidoUpdate

router= APIRouter(prefix="/pedidos", tags=["pedidos"])

@router.get("/", response_model=list[PedidoResponse], summary="listar u obtener pedidos")
def get_pedidos(db: Session= Depends(get_db)):
    return db. query(Pedido).all()

@router.get("/{id}", response_model=PedidoResponse, summary="sacar uno por ID")
def get_pedido(id: UUID, db: Session = Depends(get_db)):
    pedido = db.query(Pedido).filter(Pedido.id == id).first()
    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    return pedido

@router.post("/", response_model= PedidoResponse, summary= "crea uno nuevo")
def create_pedido(pedido: PedidoCreate, db:Session= Depends(get_db)):

    usuario = db.query(Usuario).filter(Usuario.id == pedido.usuario_id).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="El usuario no existe")

    direccion = db.query(Direccion).filter(Direccion.id == pedido.direccion_id).first()
    if not direccion:
        raise HTTPException(status_code=404, detail="la dirección no existe")

    nuevo= Pedido(**pedido.model_dump())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

@router.put("/{id}", response_model= PedidoResponse, summary="actualizar informacion")
def update_pedido (id: UUID, datos: PedidoUpdate, db: Session = Depends(get_db)):
    pedido = db.query(Pedido).filter(Pedido.id == id).first()
    
    if not pedido:
        raise HTTPException(status_code=404, detail="pedido no encontrado")
    for key, value in datos.model_dump(exclude_none=True).items():
        setattr(pedido, key, value)

    
    
    db.commit()
    db.refresh(pedido)
    return pedido

@router.delete("/{id}", summary="proceed")
def delete_pedido(id: UUID, db: Session = Depends(get_db)):
    pedido = db.query(Pedido).filter(Pedido.id == id).first()
    if not pedido:
        raise HTTPException(status_code=404, detail="pero nadie vino...")
    
    detalle = db.query(DetallePedido).filter(DetallePedido.pedido_id == id).first()
    if detalle:
        raise HTTPException(status_code=400, detail="Este pago tiene asuntos pendientes")

    pago = db.query(Pago).filter(Pago.pedido_id == id).first()
    if pago:
        raise HTTPException(status_code=400, detail="Este pedido tiene asuntos pendientes")

    db.delete(pedido)
    db.commit()
    return {"mensaje": "no queda nadie..."}