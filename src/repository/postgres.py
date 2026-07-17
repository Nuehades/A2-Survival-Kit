"""
PostgreSQL Repository - Your premium survival gear
Data that survives the apocalypse (and restarts)!
"""

from typing import List, Optional
import os
from dotenv import load_dotenv

load_dotenv()

class PostgresRepository:
    """Your data survival kit - PostgreSQL edition"""
    
    def __init__(self):
        self.pool = None
    
    async def initialize(self):
        """Equip your survival gear (create connection pool)"""
        try:
            import asyncpg
        except ImportError as exc:
            raise ImportError("asyncpg is required for PostgreSQL persistence") from exc

        self.pool = await asyncpg.create_pool(
            os.getenv('DATABASE_URL'),
            min_size=1,
            max_size=10
        )
        return self
    
    async def create(self, name: str, description: str) -> dict:
        """Add an item to your survival kit"""
        async with self.pool.acquire() as conn:
            row = await conn.fetchrow(
                "INSERT INTO survival_items (name, description) VALUES ($1, $2) RETURNING *",
                name, description
            )
            return dict(row)
    
    async def get_all(self) -> List[dict]:
        """Check your entire survival kit"""
        async with self.pool.acquire() as conn:
            rows = await conn.fetch("SELECT * FROM survival_items ORDER BY id")
            return [dict(row) for row in rows]
    
    async def get_by_id(self, item_id: int) -> Optional[dict]:
        """Find a specific item in your survival kit"""
        async with self.pool.acquire() as conn:
            row = await conn.fetchrow(
                "SELECT * FROM survival_items WHERE id = $1",
                item_id
            )
            return dict(row) if row else None
    
    async def update(self, item_id: int, name: str, description: str) -> Optional[dict]:
        """Repair/update an item in your survival kit"""
        async with self.pool.acquire() as conn:
            row = await conn.fetchrow(
                """UPDATE survival_items 
                   SET name = $1, description = $2, updated_at = CURRENT_TIMESTAMP 
                   WHERE id = $3 
                   RETURNING *""",
                name, description, item_id
            )
            return dict(row) if row else None
    
    async def delete(self, item_id: int) -> bool:
        """Remove an item from your survival kit (don't need it anymore!)"""
        async with self.pool.acquire() as conn:
            result = await conn.execute(
                "DELETE FROM survival_items WHERE id = $1",
                item_id
            )
            return result != "DELETE 0"
    
    async def close(self):
        """Store your survival gear away safely"""
        if self.pool:
            await self.pool.close()