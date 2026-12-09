from fastapi import APIRouter

router = APIRouter(
    prefix="/items",
    tags=['Items'],
)

@router.get("/")
def list_items():
    return [{"id": 1, "name": "Keyboard"}]

@router.get("/{item_id}")
def read_item(item_id: int):
    return {"item_id": item_id}