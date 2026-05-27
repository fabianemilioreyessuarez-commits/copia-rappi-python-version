from fastapi import FastAPI
from app.routers import usuario, direccion, comercio, repartidor, producto, pedidos, detalle_pedido, pago

app = FastAPI(
    title="copia-rappi API",
    version="0.0.1",
    description="no sé, estoy probando con python porque java no me gustó"
)

app.include_router(usuario.router)
app.include_router(repartidor.router)
app.include_router(direccion.router)
app.include_router(comercio.router)
app.include_router(producto.router)
app.include_router(pedidos.router)
app.include_router(detalle_pedido.router)
app.include_router(pago.router)

@app.get("/")
def root():
    return {"mensaje": "bienvenido a la API de copia-rappi"}