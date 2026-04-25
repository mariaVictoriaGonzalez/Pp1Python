from fastapi import FastAPI , Path, Body, Query

app = FastAPI()
app.title = "La libreria"

#db simulada

libros = [
    {"id": 1, "nombre": "Harry Potter y la piedra filosofal", "precio": 30000, "activo": True},
    {"id": 2, "nombre": "El señor de los anillos: La comunidad del anillo", "precio": 45000, "activo": True},
    {"id": 3, "nombre": "Cien años de soledad", "precio": 28000, "activo": True},
    {"id": 4, "nombre": "Don Quijote de la Mancha", "precio": 35000, "activo": True},
    {"id": 5, "nombre": "Orgullo y prejuicio", "precio": 22000, "activo": True},
    {"id": 6, "nombre": "Crónica de una muerte anunciada", "precio": 25000, "activo": True},
    {"id": 7, "nombre": "1984", "precio": 27000, "activo": True},
    {"id": 8, "nombre": "Fahrenheit 451", "precio": 26000, "activo": True},
    {"id": 9, "nombre": "El código Da Vinci", "precio": 32000, "activo": False},
    {"id": 10, "nombre": "Los juegos del hambre", "precio": 29000, "activo": True}
]


@app.get("/libros")
async def get_libros():
    libros_activos = []
    for libro in libros:
        if libro["activo"] == True:
            libros_activos.append(libro)
    return libros_activos

@app.get("/libros/{id}")
async def get_libro_by_id(id:int = Path(gt=0, description="El ID debe ser mayor a 0.")):
    for libro in libros:
        if libro["id"] == id:
            return libro
    return {"detail":"not found"}

@app.post("/libros")
async def agregar_libro(
    id:int = Body (gt=0),
    nombre:str = Body(min_length=4, max_length=50),
    precio:float = Body(ge=1000, le=999999),
    activo:bool = Body(default=True)):
    nuevo_libro = {"id":id, "nombre":nombre, "precio":precio, "activo":activo}
    return nuevo_libro

@app.delete("/libro/{id}")
async def borrar_libro(id:int, logico:bool = Query("Mantener registro?")):
    for libro in libros:
        if libro["id"] == id:
            if logico:
                libro["activo"] = False
            else:
                libros.remove(libro)
            return {"detail": "Libro borrado correctamente."}
    return {"detail":"not found"}

@app.put("/libros/{id}")
async def modificar_libro(id:int = Path(gt=0), nombre:str = Body(min_length=5, max_length=50), precio:float = Body(gt=1000, le=999999), activo:bool = Body(default=True)):
    for libro in libros:
        if libro["id"] == id:
            libro["nombre"] = nombre
            libro["precio"] = precio
            libro["activo"] = activo
            return libro
    return{"detail":"not found"}