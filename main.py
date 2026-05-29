from fastapi import FastAPI, HTTPException, Path, Query
from typing import Annotated
from pydantic import BaseModel, Field

app = FastAPI()
app.title = "La libreria"

not_found = {
    404: {
        "description": "Response not found si no se encuentra el id",
        "content": {
            "application/json": {
                "example": {
                    "detail": "Artículo no encontrado",
                }
            }
        },
    },
}

STR_CORTO = Annotated[str, Field(max_length=60)]
PRECIO = Annotated[float, Field(gt=1000, lt=999999)]
BOOL_ACTIVO = Annotated[bool, Field(description="Disponible?")]
INT_POSITIVO = Annotated[int, Field(gt=0)]


class LibroSchema(BaseModel):
    id: INT_POSITIVO
    nombre: STR_CORTO
    precio: PRECIO
    activo: BOOL_ACTIVO = True


class LibroUpdateSchema(BaseModel):
    nombre: STR_CORTO
    precio: PRECIO
    activo: BOOL_ACTIVO = True


# db simulada

libros = [
    {
        "id": 1,
        "nombre": "Harry Potter y la piedra filosofal",
        "precio": 30000,
        "activo": True,
    },
    {
        "id": 2,
        "nombre": "El señor de los anillos: La comunidad del anillo",
        "precio": 45000,
        "activo": True,
    },
    {
        "id": 3,
        "nombre": "Cien años de soledad",
        "precio": 28000,
        "activo": True,
    },
    {
        "id": 4,
        "nombre": "Don Quijote de la Mancha",
        "precio": 35000,
        "activo": True,
    },
    {
        "id": 5,
        "nombre": "Orgullo y prejuicio",
        "precio": 22000,
        "activo": True,
    },
    {
        "id": 6,
        "nombre": "Crónica de una muerte anunciada",
        "precio": 25000,
        "activo": True,
    },
    {
        "id": 7,
        "nombre": "1984",
        "precio": 27000,
        "activo": True,
    },
    {
        "id": 8,
        "nombre": "Fahrenheit 451",
        "precio": 26000,
        "activo": True,
    },
    {
        "id": 9,
        "nombre": "El código Da Vinci",
        "precio": 32000,
        "activo": False,
    },
    {
        "id": 10,
        "nombre": "Los juegos del hambre",
        "precio": 29000,
        "activo": True,
    },
]


@app.get("/libros", response_model=list[LibroSchema])
async def get_libros():
    libros_activos = []
    for libro in libros:
        if libro["activo"] == True:
            libros_activos.append(libro)
    return libros_activos


@app.get("/libros/{id}", responses=not_found, response_model=LibroSchema)
async def get_libro_by_id(id: INT_POSITIVO):
    for libro in libros:
        if libro["id"] == id:
            return libro
    raise HTTPException(status_code=404, detail="Artículo no encontrado")


@app.post("/libros", response_model=list[LibroSchema])
async def agregar_libro(nuevo_libro: LibroSchema):
    libros.append(nuevo_libro.model_dump())
    return libros


@app.delete("/libro/{id}", responses=not_found, response_model=LibroSchema)
async def borrar_libro(id: INT_POSITIVO, logico: BOOL_ACTIVO = True) -> LibroSchema:
    for libro in libros:
        if libro["id"] == id:
            if logico:
                libro["activo"] = False
            else:
                libros.remove(libro)
            return libro
    raise HTTPException(status_code=404, detail="Artículo no encontrado")


@app.put("/libros/{id}", responses=not_found, response_model=LibroSchema)
async def modificar_libro(id: INT_POSITIVO, libro_a_editar: LibroUpdateSchema):
    for libro in libros:
        if libro["id"] == id:
            libro["nombre"] = libro_a_editar.nombre
            libro["precio"] = libro_a_editar.precio
            libro["activo"] = libro_a_editar.activo
            return libro
    raise HTTPException(status_code=404, detail="Artículo no encontrado")
