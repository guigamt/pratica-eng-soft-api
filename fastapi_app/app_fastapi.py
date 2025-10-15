from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, List

app = FastAPI(title="FastAPI Hello + REST")

class Item(BaseModel):
    id: int | None = None
    name: str

@app.get("/hello")
def hello():
    return {"message": "Hello, World!"}

items: Dict[int, Item] = {}
next_id = 1

@app.get("/items", response_model=List[Item])
def list_items():
    return list(items.values())

@app.post("/items", response_model=Item, status_code=201)
def create_item(item: Item):
    global next_id
    if not item.name:
        raise HTTPException(status_code=400, detail="Field 'name' is required")
    item.id = next_id
    items[next_id] = item
    next_id += 1
    return item

@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Not found")
    return items[item_id]

@app.put("/items/{item_id}", response_model=Item)
def update_item(item_id: int, item: Item):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Not found")
    if not item.name:
        raise HTTPException(status_code=400, detail="Field 'name' is required")
    existing = items[item_id]
    existing.name = item.name
    return existing

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Not found")
    del items[item_id]
    return {"deleted": True}
