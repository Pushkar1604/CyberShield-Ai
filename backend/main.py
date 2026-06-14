from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database.connection import engine
from app.database.base import Base

# Database Models
import app.database.models
import app.database.asset_models
import app.database.port_models
import app.database.scan_models
import app.database.scan_history_models

# Routers
from app.auth.auth_routes import router as auth_router
from app.scanner.scanner_routes import router as scanner_router
from app.scanner.asset_routes import router as asset_router
from app.dashboard.dashboard_routes import router as dashboard_router
from app.dashboard.activity_routes import router as activity_router
from app.ai.ai_routes import router as ai_router

from app.api.report_routes import router as report_router
from app.api.assets_routes import router as assets_router
from app.api.history_routes import router as history_router

print("Database URL:", engine.url)
print("Tables before create:", Base.metadata.tables.keys())

Base.metadata.create_all(bind=engine)

print("Tables after create:", Base.metadata.tables.keys())

app = FastAPI(
    title="CyberShield AI"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register Routers
app.include_router(auth_router)
app.include_router(scanner_router)
app.include_router(asset_router)
app.include_router(dashboard_router)
app.include_router(ai_router)
app.include_router(activity_router)
app.include_router(report_router)
app.include_router(assets_router)
app.include_router(history_router)

@app.get("/")
def home():
    return {
        "message": "CyberShield AI Running"
    }