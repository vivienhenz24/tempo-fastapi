from fastapi import FastAPI, HTTPException, Depends, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from bson import ObjectId
from datetime import datetime

from app.core.database import connect_to_mongo, close_mongo_connection, get_database
from app.core.config import settings
from app.models.item import ItemModel, ItemCreate, ItemUpdate
from app.schemas.item import ItemResponse, ItemListResponse

app = FastAPI(
    title=settings.app_name,
    description="A FastAPI application with MongoDB",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database startup and shutdown events
@app.on_event("startup")
async def startup_db_client():
    await connect_to_mongo()

@app.on_event("shutdown")
async def shutdown_db_client():
    await close_mongo_connection()

@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "Welcome to Tempo FastAPI with MongoDB!"}

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "database": "MongoDB"}

@app.get("/items", response_model=ItemListResponse)
async def get_items(
    page: int = Query(1, ge=1, description="Page number"),
    size: int = Query(10, ge=1, le=100, description="Page size"),
    db=Depends(get_database)
):
    """Get all items with pagination"""
    skip = (page - 1) * size
    
    # Get total count
    total = await db.items.count_documents({})
    
    # Get items with pagination
    cursor = db.items.find({}).skip(skip).limit(size).sort("created_at", -1)
    items = await cursor.to_list(length=size)
    
    # Convert to response format
    item_responses = [ItemResponse(**item) for item in items]
    
    return ItemListResponse(
        items=item_responses,
        total=total,
        page=page,
        size=size
    )

@app.get("/items/{item_id}", response_model=ItemResponse)
async def get_item(item_id: str, db=Depends(get_database)):
    """Get a specific item by ID"""
    if not ObjectId.is_valid(item_id):
        raise HTTPException(status_code=400, detail="Invalid item ID format")
    
    item = await db.items.find_one({"_id": ObjectId(item_id)})
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    
    return ItemResponse(**item)

@app.post("/items", response_model=ItemResponse)
async def create_item(item: ItemCreate, db=Depends(get_database)):
    """Create a new item"""
    item_dict = item.dict()
    item_dict["created_at"] = datetime.utcnow()
    item_dict["updated_at"] = datetime.utcnow()
    
    result = await db.items.insert_one(item_dict)
    created_item = await db.items.find_one({"_id": result.inserted_id})
    
    return ItemResponse(**created_item)

@app.put("/items/{item_id}", response_model=ItemResponse)
async def update_item(item_id: str, item_update: ItemUpdate, db=Depends(get_database)):
    """Update an existing item"""
    if not ObjectId.is_valid(item_id):
        raise HTTPException(status_code=400, detail="Invalid item ID format")
    
    # Check if item exists
    existing_item = await db.items.find_one({"_id": ObjectId(item_id)})
    if existing_item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    
    # Update only provided fields
    update_dict = {k: v for k, v in item_update.dict().items() if v is not None}
    if update_dict:
        update_dict["updated_at"] = datetime.utcnow()
        await db.items.update_one(
            {"_id": ObjectId(item_id)}, 
            {"$set": update_dict}
        )
    
    # Return updated item
    updated_item = await db.items.find_one({"_id": ObjectId(item_id)})
    return ItemResponse(**updated_item)

@app.delete("/items/{item_id}")
async def delete_item(item_id: str, db=Depends(get_database)):
    """Delete an item"""
    if not ObjectId.is_valid(item_id):
        raise HTTPException(status_code=400, detail="Invalid item ID format")
    
    item = await db.items.find_one({"_id": ObjectId(item_id)})
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    
    await db.items.delete_one({"_id": ObjectId(item_id)})
    return {"message": f"Item '{item['name']}' deleted successfully"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
