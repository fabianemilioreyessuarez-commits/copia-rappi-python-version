from fastapi import APIRouter, HTTPException, Depends
from uuid import UUID
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.producto import Producto
from app.models.comercio import Comercio
from app.schemas import ComercioResponse, ComercioCreate

router = APIRouter(prefix="/comercios", tags=["comercios"])

@router.get("/", response_model=list[ComercioResponse], summary="listar u obtener comercios")
def get_comercios(db: Session= Depends(get_db)):
    return db. query(Comercio).all()

@router.get("/{id}", response_model= ComercioResponse, summary="sacar uno por ID")
def get_comercio(id: UUID, db: Session= Depends(get_db)):
    comercio= db.query(Comercio).filter(Comercio.id == id).first()
    if not comercio:
        raise HTTPException(status_code=404, detail="Comercio no encontrada")
    return comercio

@router.post("/", response_model= ComercioResponse, summary= "crea uno nuevo")
def create_comercio(comercio: ComercioCreate, db:Session= Depends(get_db)):
    nuevo= Comercio(**comercio.model_dump())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

@router.put("/{id}", response_model= ComercioResponse, summary="actualizar informacion")
def update_comnercio (id: UUID, datos: ComercioCreate, db: Session = Depends(get_db)):
    comercio = db.query(Comercio).filter(Comercio.id == id).first()
    if not comercio:
        raise HTTPException(status_code=404, detail="comercio no encontrado")
    for key, value in datos.model_dump(exclude_none=True).items():
        setattr(comercio, key, value)
    
    db.commit()
    db.refresh(comercio)
    return comercio

@router.delete("/{id}", summary="proceed")
def delete_comercio(id: UUID, db: Session = Depends(get_db)):
    comercio = db.query(Comercio).filter(Comercio.id == id).first()
    if not comercio:
        raise HTTPException(status_code=404, detail="pero nadie vino...")
    
    producto = db.query(Producto).filter(Producto.comercio_id == id).first()
    if producto:
        raise HTTPException(status_code=400, detail="No puedes eliminar este comercio porque tiene productos asociados")
    
    db.delete(comercio)
    db.commit()
    return {"mensaje": "Comercio eliminado"}