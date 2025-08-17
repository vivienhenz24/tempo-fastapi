from typing import Optional, List
from pydantic import BaseModel, Field
from datetime import datetime


class ItemResponse(BaseModel):
    id: str = Field(..., alias="_id")
    name: str
    description: Optional[str] = None
    price: float
    is_available: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        populate_by_name = True
        json_schema_extra = {
            "example": {
                "id": "507f1f77bcf86cd799439011",
                "name": "Sample Item",
                "description": "This is a sample item",
                "price": 29.99,
                "is_available": True,
                "created_at": "2023-01-01T00:00:00",
                "updated_at": "2023-01-01T00:00:00"
            }
        }


class ItemListResponse(BaseModel):
    items: List[ItemResponse]
    total: int
    page: int
    size: int

    class Config:
        json_schema_extra = {
            "example": {
                "items": [
                    {
                        "id": "507f1f77bcf86cd799439011",
                        "name": "Sample Item",
                        "description": "This is a sample item",
                        "price": 29.99,
                        "is_available": True,
                        "created_at": "2023-01-01T00:00:00",
                        "updated_at": "2023-01-01T00:00:00"
                    }
                ],
                "total": 1,
                "page": 1,
                "size": 10
            }
        }
