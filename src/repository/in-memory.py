from typing import List, Optional
from datetime import datetime

class InMemoryRepository:
    def __init__(self):
        self.items = {}
        self.next_id = 1
    
    async def create(self, name: str, description: str) -> dict:
        item_id = self.next_id
        self.next_id += 1
        now = datetime.now().isoformat()
        item = {
            'id': item_id,
            'name': name,
            'description': description,
            'created_at': now,
            'updated_at': now
        }
        self.items[item_id] = item
        return item
    
    async def get_all(self) -> List[dict]:
        return list(self.items.values())
    
    async def get_by_id(self, item_id: int) -> Optional[dict]:
        return self.items.get(item_id)
    
    async def update(self, item_id: int, name: str, description: str) -> Optional[dict]:
        if item_id not in self.items:
            return None
        self.items[item_id]['name'] = name
        self.items[item_id]['description'] = description
        self.items[item_id]['updated_at'] = datetime.now().isoformat()
        return self.items[item_id]
    
    async def delete(self, item_id: int) -> bool:
        if item_id not in self.items:
            return False
        del self.items[item_id]
        return True