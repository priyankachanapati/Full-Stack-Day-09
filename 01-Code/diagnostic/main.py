from fastapi import FastAPI
from pydantic import BaseModel


class Item(BaseModel):
    id: int
    name: str


ITEMS: list[Item] = [
    Item(id=1, name="Laptop"),
    Item(id=2, name="Monitor"),
    Item(id=3, name="Keyboard"),
]

app = FastAPI(title="Day 9 diagnostic")


@app.get("/items")
def list_items() -> list[Item]:
    return ITEMS
