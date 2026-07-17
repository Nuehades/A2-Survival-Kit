from datetime import datetime
from typing import List, Optional

class InMemoryRepository:
    def __init__(self):
        self.items = []
        self.next_id = 1

    async def create(self, name: str, description: str) -> dict:
        item = {
            "id": self.next_id,
            "name": name,
            "description": description,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }
        self.items.append(item)
        self.next_id += 1
        return item

    async def get_all(self) -> List[dict]:
        return list(self.items)

    async def get_by_id(self, item_id: int) -> Optional[dict]:
        return next((item for item in self.items if item["id"] == item_id), None)

    async def update(self, item_id: int, name: str, description: str) -> Optional[dict]:
        item = await self.get_by_id(item_id)
        if item:
            item["name"] = name
            item["description"] = description
            item["updated_at"] = datetime.utcnow()
        return item

    async def delete(self, item_id: int) -> bool:
        item = await self.get_by_id(item_id)
        if item:
            self.items.remove(item)
            return True
        return False

    async def close(self):
        return None
