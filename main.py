from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from Database import get_connection

app = FastAPI(
    title="API CRUD Productos",
    description="CRUD para productos y categorías",
)

# Redirigir a Swagger
@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse(url="/docs")


# =========================
# MODELO Pydantic
# =========================
class Producto(BaseModel):
    nombre: str
    costo: float
    stock: int
    peso: float
    precio_venta: float
    categoria_id: int


# =========================
# GET - LISTAR PRODUCTOS
# =========================
@app.get("/productos")
def get_productos():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT 
            p.id,
            p.nombre AS producto,
            c.nombre AS categoria,
            p.costo,
            p.stock,
            p.peso,
            p.precio_venta
        FROM productos p
        JOIN categorias c ON p.categoria_id = c.id
    """)
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result


# =========================
# GET - PRODUCTO POR ID
# =========================
@app.get("/productos/{producto_id}")
def get_producto(producto_id: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT * FROM productos WHERE id = %s
    """, (producto_id,))
    producto = cursor.fetchone()
    cursor.close()
    conn.close()

    if producto is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    return producto


# =========================
# POST - CREAR PRODUCTO
# =========================
@app.post("/productos")
def create_producto(producto: Producto):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO productos
        (nombre, costo, stock, peso, precio_venta, categoria_id)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (
        producto.nombre,
        producto.costo,
        producto.stock,
        producto.peso,
        producto.precio_venta,
        producto.categoria_id
    ))
    conn.commit()
    cursor.close()
    conn.close()
    return {"mensaje": "Producto creado correctamente"}


# =========================
# PUT - ACTUALIZAR PRODUCTO
# =========================
@app.put("/productos/{producto_id}")
def update_producto(producto_id: int, producto: Producto):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE productos
        SET nombre=%s, costo=%s, stock=%s, peso=%s, precio_venta=%s, categoria_id=%s
        WHERE id=%s
    """, (
        producto.nombre,
        producto.costo,
        producto.stock,
        producto.peso,
        producto.precio_venta,
        producto.categoria_id,
        producto_id
    ))
    conn.commit()
    cursor.close()
    conn.close()
    return {"mensaje": "Producto actualizado correctamente"}


# =========================
# DELETE - ELIMINAR PRODUCTO
# =========================
@app.delete("/productos/{producto_id}")
def delete_producto(producto_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM productos WHERE id=%s", (producto_id,))
    conn.commit()
    cursor.close()
    conn.close()
    return {"mensaje": "Producto eliminado correctamente"}
