"""
Revision Planning API Routes
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
from datetime import datetime, timedelta
from app.core.supabase import supabase_client

router = APIRouter()


class CreateRevisionPlanRequest(BaseModel):
    title: str
    exam_date: str  # ISO date string
    chapter_ids: List[str]
    daily_goal_hours: float = 2.0


@router.post("/create")
async def create_revision_plan(user_id: str, plan_data: CreateRevisionPlanRequest):
    """Create a personalized revision plan"""
    try:
        exam_date = datetime.fromisoformat(plan_data.exam_date.replace('Z', '+00:00'))
        today = datetime.utcnow()
        days_until_exam = (exam_date - today).days
        
        if days_until_exam < 1:
            raise HTTPException(
                status_code=400, 
                detail="Exam date must be in the future"
            )
        
        # Create revision plan
        plan_result = supabase_client.table("revision_plans").insert({
            "user_id": user_id,
            "title": plan_data.title,
            "exam_date": exam_date.date().isoformat(),
            "total_chapters": len(plan_data.chapter_ids),
            "daily_goal_hours": plan_data.daily_goal_hours,
            "is_active": True
        }).execute()
        
        plan_id = plan_result.data[0]["id"]
        
        # Calculate schedule
        total_hours_available = days_until_exam * plan_data.daily_goal_hours
        hours_per_chapter = total_hours_available / len(plan_data.chapter_ids)
        
        # Distribute chapters across available days
        chapters_per_day = max(1, len(plan_data.chapter_ids) // days_until_exam)
        
        schedule_items = []
        current_date = today
        chapter_index = 0
        
        while chapter_index < len(plan_data.chapter_ids):
            chapters_for_today = plan_data.chapter_ids[
                chapter_index:chapter_index + chapters_per_day
            ]
            
            for chapter_id in chapters_for_today:
                schedule_items.append({
                    "revision_plan_id": plan_id,
                    "chapter_id": chapter_id,
                    "user_id": user_id,
                    "scheduled_date": current_date.date().isoformat(),
                    "estimated_hours": hours_per_chapter,
                    "completed": False
                })
            
            chapter_index += len(chapters_for_today)
            current_date += timedelta(days=1)
        
        # Insert schedule items
        if schedule_items:
            supabase_client.table("revision_schedule").insert(
                schedule_items
            ).execute()
        
        return {
            "success": True,
            "plan_id": plan_id,
            "message": f"Revision plan created with {len(schedule_items)} scheduled items",
            "days_until_exam": days_until_exam
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/plans")
async def get_revision_plans(user_id: str):
    """Get all revision plans for user"""
    try:
        result = supabase_client.table("revision_plans").select(
            "*"
        ).eq("user_id", user_id).order("created_at", desc=True).execute()
        
        return {
            "success": True,
            "plans": result.data
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/plan/{plan_id}")
async def get_revision_plan(plan_id: str, user_id: str):
    """Get revision plan with schedule"""
    try:
        # Get plan
        plan_result = supabase_client.table("revision_plans").select(
            "*"
        ).eq("id", plan_id).eq("user_id", user_id).execute()
        
        if not plan_result.data:
            raise HTTPException(status_code=404, detail="Plan not found")
        
        plan = plan_result.data[0]
        
        # Get schedule
        schedule_result = supabase_client.table("revision_schedule").select(
            "*, chapters(id, title, chapter_number)"
        ).eq("revision_plan_id", plan_id).order("scheduled_date").execute()
        
        plan["schedule"] = schedule_result.data
        
        return {
            "success": True,
            "plan": plan
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/today")
async def get_today_schedule(user_id: str):
    """Get today's revision schedule"""
    try:
        today = datetime.utcnow().date().isoformat()
        
        result = supabase_client.table("revision_schedule").select(
            "*, chapters(id, title, chapter_number, document_id)"
        ).eq("user_id", user_id).eq("scheduled_date", today).execute()
        
        return {
            "success": True,
            "schedule": result.data,
            "date": today
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.put("/schedule/{schedule_id}/complete")
async def mark_schedule_complete(schedule_id: str, user_id: str, notes: str = ""):
    """Mark a schedule item as completed"""
    try:
        result = supabase_client.table("revision_schedule").update({
            "completed": True,
            "completed_at": datetime.utcnow().isoformat(),
            "notes": notes
        }).eq("id", schedule_id).eq("user_id", user_id).execute()
        
        if not result.data:
            raise HTTPException(status_code=404, detail="Schedule item not found")
        
        # Update plan's completed chapters count
        schedule_item = result.data[0]
        plan_id = schedule_item["revision_plan_id"]
        
        completed_count = supabase_client.table("revision_schedule").select(
            "id", count="exact"
        ).eq("revision_plan_id", plan_id).eq("completed", True).execute()
        
        supabase_client.table("revision_plans").update({
            "completed_chapters": completed_count.count
        }).eq("id", plan_id).execute()
        
        return {
            "success": True,
            "schedule_item": result.data[0]
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/progress")
async def get_revision_progress(user_id: str):
    """Get overall revision progress"""
    try:
        # Get active plans
        plans = supabase_client.table("revision_plans").select(
            "*"
        ).eq("user_id", user_id).eq("is_active", True).execute()
        
        progress_data = []
        
        for plan in plans.data:
            total = plan["total_chapters"]
            completed = plan["completed_chapters"]
            progress_percentage = (completed / total * 100) if total > 0 else 0
            
            days_remaining = (
                datetime.fromisoformat(plan["exam_date"]) - datetime.utcnow()
            ).days
            
            progress_data.append({
                "plan_id": plan["id"],
                "title": plan["title"],
                "exam_date": plan["exam_date"],
                "days_remaining": days_remaining,
                "total_chapters": total,
                "completed_chapters": completed,
                "progress_percentage": progress_percentage
            })
        
        return {
            "success": True,
            "progress": progress_data
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
