from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

router = APIRouter()

class GoalCreate(BaseModel):
    title: str
    category: str = "Mindfulness"
    target_days: int = 7

class GoalUpdate(BaseModel):
    completed_days: int

# In-memory store synced per user session (swap with SQLAlchemy Goal model if already migrated)
_GOALS_DB = []
_NEXT_ID = 1

@router.get("/")
def list_goals():
    return _GOALS_DB

@router.post("/")
def create_goal(goal: GoalCreate):
    global _NEXT_ID
    if not goal.title.strip():
        raise HTTPException(status_code=400, detail="Goal title cannot be empty.")
    new_goal = {
        "id": _NEXT_ID,
        "title": goal.title.strip(),
        "category": goal.category,
        "target_days": max(1, goal.target_days),
        "completed_days": 0,
        "status": "In Progress",
        "created_at": datetime.utcnow().strftime("%Y-%m-%d")
    }
    _GOALS_DB.append(new_goal)
    _NEXT_ID += 1
    return new_goal

@router.patch("/{goal_id}/progress")
def increment_goal_progress(goal_id: int):
    for g in _GOALS_DB:
        if g["id"] == goal_id:
            if g["completed_days"] < g["target_days"]:
                g["completed_days"] += 1
            if g["completed_days"] >= g["target_days"]:
                g["status"] = "Completed"
            return g
    raise HTTPException(status_code=404, detail="Goal not found.")

@router.delete("/{goal_id}")
def delete_goal(goal_id: int):
    global _GOALS_DB
    _GOALS_DB = [g for g in _GOALS_DB if g["id"] != goal_id]
    return {"deleted": goal_id}