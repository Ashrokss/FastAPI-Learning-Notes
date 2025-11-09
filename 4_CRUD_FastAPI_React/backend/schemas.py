# Explanation:
# Schemas define the structure of our data when sending/receiving from the API
# ItemCreate is used when creating a new item (doesn't need an ID yet)
# Item is used when returning data (includes the ID)
# orm_mode = True allows converting from database models to Pydantic models

from pydantic import BaseModel

# Base schema with common attributes
class ItemBase(BaseModel):
    name: str
    description: str = None

# Schema for creating a new item
class ItemCreate(ItemBase):
    pass

# Schema for reading/returning an item (includes id)
class Item(ItemBase):
    id: int

    class Config:
        from_attributes = True 
        # orm_mode = True