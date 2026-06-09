from typing import Dict, Union
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(
    title="API de Prueba para SonarQube",
    description="API limpia y validada para pruebas de calidad de código.",
    version="1.0.0",
)


class Item(BaseModel):
    """Modelo de datos para validar la entrada de forma segura."""

    name: str = Field(..., min_length=1, max_length=50, description="Nombre del ítem")
    price: float = Field(..., gt=0, description="Precio debe ser mayor a cero")


# Base de datos simulada en memoria
ITEMS_DB: Dict[int, Dict[str, Union[str, float]]] = {
    1: {"name": "Laptop", "price": 999.99},
    2: {"name": "Mouse", "price": 25.50},
}


@app.get("/", status_code=status.HTTP_200_OK)
def read_root() -> Dict[str, str]:
    """Endpoint raíz con tipado de retorno explícito."""
    return {"status": "healthy", "message": "API operativa"}


@app.get("/items/{item_id}", status_code=status.HTTP_200_OK)
def read_item(item_id: int) -> Dict[str, Union[str, float]]:
    """Busca un ítem y maneja errores de forma segura."""
    if item_id not in ITEMS_DB:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Ítem con ID {item_id} no fue encontrado",
        )
    return ITEMS_DB[item_id]


@app.post("/items/", status_code=status.HTTP_201_CREATED)
def create_item(item: Item) -> Dict[str, Union[str, float, Item]]:
    """Crea un nuevo ítem validando el esquema."""
    new_id = max(ITEMS_DB.keys()) + 1 if ITEMS_DB else 1
    ITEMS_DB[new_id] = {"name": item.name, "price": item.price}
    return {"id": new_id, "item": item}
