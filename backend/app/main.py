from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from backend.app.db.session import get_db

# Import our routers
from backend.app.api.v1.endpoints.auth import router as auth_router
from backend.app.api.v1.endpoints.analytics import router as analytics_router
from backend.app.api.v1.endpoints.goals import router as goals_router
from backend.app.api.v1.endpoints.assistant import router as assistant_router
from backend.app.api.v1.endpoints.admin import router as admin_router

app = FastAPI(title="AI Employee Wellness System")

# Connect routers to the app
app.include_router(admin_router, prefix="/api/v1/admin", tags=["Admin"])
app.include_router(auth_router, prefix="/api/v1/auth", tags=["Authentication"])
app.include_router(analytics_router, prefix="/api/v1/analytics", tags=["Analytics"])
app.include_router(goals_router, prefix="/api/v1/goals", tags=["Goals"])
app.include_router(assistant_router, prefix="/api/v1/assistant", tags=["Assistant"])
@app.get("/api/v1/health/")
def health_check():
    return {"status": "ok", "message": "Wellness API is up and running!"}

@app.get("/api/v1/db-check/")
def test_db_connection(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"status": "success", "message": "Database connection is working perfectly!"}
    except Exception as e:
        return {"status": "error", "message": f"Database connection failed: {e}"}