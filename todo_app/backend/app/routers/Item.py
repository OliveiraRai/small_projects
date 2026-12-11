from fastapi import APIRouter, status, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from decimal import Decimal
from app.database import get_db
from app.schemas import ItemRead, ItemPatch
from app.models import Item

router = APIRouter(
    prefix="/items",
    tags=['Items'],
)

@router.post("/create", response_model=ItemRead, status_code=status.HTTP_201_CREATED)
def create_item(db: Session = Depends(get_db)):
    statement = select(Item)
    has_item = db.scalars(statement).first()
    
    if has_item:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="There cannot be more than one record at database"
        )
    
    item = Item(name="keyboard", price=Decimal("19.99"))
    
    db.add(item)
    db.commit()
    db.refresh(item)
    
    return item
    
@router.get("/{item_id}", response_model=ItemRead, status_code=status.HTTP_200_OK)
def read_item(item_id: int, db: Session = Depends(get_db)):
    statement = select(Item).filter_by(id=item_id)
    item = db.scalars(statement).first()
    
    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found",
        )
        
    return item

@router.get("/", status_code=status.HTTP_200_OK)
def read_items(db: Session = Depends(get_db)):
    items = db.scalars(select(Item)).all()
    
    if len(items) == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No item found",
        )
        
    return items

@router.delete("/{item_id}", status_code=status.HTTP_200_OK)
def delete_item(item_id: int, db: Session = Depends(get_db)):
    statement = select(Item).filter_by(id=item_id)
    item = db.scalars(statement).first()
    
    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="There is no item with that id"
        )
    
    db.delete(item)
    db.commit()
    
    return {"status": "success"}

@router.patch("/{item_id}", response_model=ItemRead, status_code=status.HTTP_200_OK)
def update_item(item_id: int, payload: ItemPatch, db: Session = Depends(get_db)):
    item = db.scalars(select(Item).where(Item.id == item_id)).first()
    
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="There is no item with that id"
        )
    
    update_data = payload.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(item, key, value)
        
    db.commit()
    db.refresh(item)
    
    return item