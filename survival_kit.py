# survival-kit.py
"""
A2 Survival Kit - Main Application
Your data survival solution!
"""

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request
from src.service import ItemService
import src.routes as routes
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="A2 Survival Kit",
    description="Data that survives restarts!",
    version="1.0.0"
)

templates = Jinja2Templates(directory="templates")

@app.on_event("startup")
async def startup_survival_kit():
    """Pack your survival gear (initialize repository)"""
    repo = None

    if os.getenv('DATABASE_URL'):
        try:
            from src.repository.postgres import PostgresRepository

            repo = await PostgresRepository().initialize()
            print("✅ Survival Kit: PostgreSQL equipped!")
        except Exception as exc:
            print("⚠️  Survival Kit: PostgreSQL unavailable, falling back to in-memory storage")
            print(f"  Reason: {exc}")

    if repo is None:
        from src.repository.in_memory import InMemoryRepository

        repo = InMemoryRepository()
        print("⚠️  Survival Kit: In-memory mode (data won't survive restarts)")

    routes.service = ItemService(repo)
    app.state.repo = repo

    print(" A2 Survival Kit is ready!")
    print(" API available at http://localhost:8000")
    print(" Docs available at http://localhost:8000/docs")

@app.on_event("shutdown")
async def shutdown_survival_kit():
    """Pack up your survival gear"""
    if hasattr(app.state, 'repo') and hasattr(app.state.repo, 'close'):
        await app.state.repo.close()
        print(" Survival Kit packed away safely")

@app.get("/", response_class=HTMLResponse)
async def survival_check(request: Request):
    """Serve the browser UI for the survival kit."""
    return templates.TemplateResponse("index.html", {"request": request})

# Include your survival routes
app.include_router(routes.router)