from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
from datetime import datetime

router = APIRouter()

class ItemCreate(BaseModel):
    name: str
    description: str

class ItemResponse(BaseModel):
    id: int
    name: str
    description: str
    created_at: datetime
    updated_at: datetime

# Service will be injected by main.py
service = None


def _get_service():
    if service is None:
        raise HTTPException(status_code=503, detail="Service is not initialized")
    return service


@router.post("/items", response_model=ItemResponse)
async def create_item(item: ItemCreate):
    try:
        svc = _get_service()
        result = await svc.create_item(item.name, item.description)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/items", response_model=List[ItemResponse])
async def get_items():
    svc = _get_service()
    return await svc.get_all_items()


@router.get("/items/{item_id}", response_model=ItemResponse)
async def get_item(item_id: int):
    svc = _get_service()
    item = await svc.get_item(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@router.put("/items/{item_id}", response_model=ItemResponse)
async def update_item(item_id: int, item: ItemCreate):
    try:
        svc = _get_service()
        result = await svc.update_item(item_id, item.name, item.description)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400 if "at least" in str(e) else 404, detail=str(e))


@router.delete("/items/{item_id}")
async def delete_item(item_id: int):
    svc = _get_service()
    deleted = await svc.delete_item(item_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"message": "Item deleted"}