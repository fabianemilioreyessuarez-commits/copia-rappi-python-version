from fastapi import APIRouter, HTTPException, Depends
from uuid import UUID
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.detalle_pedido import DetallePedido
from app.models.producto import Producto
from app.models.comercio import Comercio
from app.schemas import ProductoCreate, ProductoResponse, ProductoUpdate

router= APIRouter(prefix="/productos", tags=["productos"])

@router.get("/", response_model=list[ProductoResponse], summary="listar u obtener productos")
def get_productos(db: Session= Depends(get_db)):
    return db. query(Producto).all()

@router.get("/{id}", response_model= ProductoResponse, summary="sacar uno por ID")
def get_producto(id: UUID, db: Session= Depends(get_db)):

    producto= db.query(Producto).filter(Producto.id == id).first()
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrada")
    return producto

@router.post("/", response_model= ProductoResponse, summary= "crea uno nuevo")
def create_producto(producto: ProductoCreate, db:Session= Depends(get_db)):

    comercio = db.query(Comercio).filter(Comercio.id == producto.comercio_id).first()
    if not comercio:
        raise HTTPException(status_code=404, detail="El comercio no existe")

    nuevo= Producto(**producto.model_dump())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

@router.put("/{id}", response_model= ProductoResponse, summary="actualizar informacion")
def update_producto (id: UUID, datos: ProductoUpdate, db: Session = Depends(get_db)):
    producto = db.query(Producto).filter(Producto.id == id).first()

    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrada")
    for key, value in datos.model_dump(exclude_none=True).items():
        setattr(producto, key, value)
    db.commit()
    db.refresh(producto)
    return producto

@router.delete("/{id}", summary="Proceed")
def delete_producto(id: UUID, db: Session = Depends(get_db)):
    producto = db.query(Producto).filter(Producto.id == id).first()

    if not producto:
        raise HTTPException(status_code=404, detail="pero nadie vino...")
   
    detalle = db.query(DetallePedido).filter(DetallePedido.producto_id == id).first()
    if detalle:
       raise HTTPException(status_code=400, detail="Este producto tiene pedidos asociados")
    
    db.delete(producto)
    db.commit()
    return {"mensaje": "Producto eliminado"}