from typing import List, Optional

class ItemService:
    def __init__(self, repository):
        self.repository = repository
    
    async def create_item(self, name: str, description: str) -> dict:
        """Create a new item"""
        if not name or len(name) < 3:
            raise ValueError("Name must be at least 3 characters")
        return await self.repository.create(name, description)
    
    async def get_all_items(self) -> List[dict]:
        """Get all items"""
        return await self.repository.get_all()
    
    async def get_item(self, item_id: int) -> Optional[dict]:
        """Get item by ID"""
        return await self.repository.get_by_id(item_id)
    
    async def update_item(self, item_id: int, name: str, description: str) -> dict:
        """Update an item"""
        if not name or len(name) < 3:
            raise ValueError("Name must be at least 3 characters")
        item = await self.repository.update(item_id, name, description)
        if not item:
            raise ValueError(f"Item with ID {item_id} not found")
        return item
    
    async def delete_item(self, item_id: int) -> bool:
        """Delete an item"""
        return await self.repository.delete(item_id)