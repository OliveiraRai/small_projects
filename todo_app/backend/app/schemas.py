from decimal import Decimal
from pydantic import BaseModel, Field, ConfigDict

class BaseItem(BaseModel):
    name: str = Field(max_length=255)
    price: Decimal = Field(max_digits=10, decimal_places=2)
    
class ItemCreate(BaseItem):
    pass

class ItemRead(BaseItem):
    id: int
    model_config = ConfigDict(from_attributes=True)
    
class ItemPatch(BaseItem):
    name: str | None = Field(default=None, max_length=255)
    price: Decimal | None = Field(default=None, max_digits=10, decimal_places=2)