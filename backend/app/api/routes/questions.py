"""
Questions API Routes
"""

from fastapi import APIRouter, HTTPException, Query
from typing import Optional
from app.core.supabase import supabase_client

router = APIRouter()


@router.get("/chapter/{chapter_id}")
async def get_questions_by_chapter(
    chapter_id: str, 
    user_id: str,
    question_type: Optional[str] = None,
    marks: Optional[int] = None,
    priority: Optional[str] = None
):
    """Get questions for a specific chapter with optional filters"""
    try:
        query = supabase_client.table("questions").select("*").eq(
            "chapter_id", chapter_id
        ).eq("user_id", user_id)
        
        if question_type:
            query = query.eq("question_type", question_type)
        
        if marks:
            query = query.eq("marks", marks)
        
        if priority:
            query = query.eq("priority", priority)
        
        result = query.order("exam_likelihood", desc=True).execute()
        
        # If MCQ, fetch options
        for question in result.data:
            if question["question_type"] == "mcq":
                options_result = supabase_client.table("mcq_options").select(
                    "*"
                ).eq("question_id", question["id"]).order("option_order").execute()
                question["options"] = options_result.data
        
        return {
            "success": True,
            "questions": result.data
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{question_id}")
async def get_question(question_id: str, user_id: str):
    """Get specific question with options (if MCQ)"""
    try:
        result = supabase_client.table("questions").select(
            "*"
        ).eq("id", question_id).eq("user_id", user_id).execute()
        
        if not result.data:
            raise HTTPException(status_code=404, detail="Question not found")
        
        question = result.data[0]
        
        # If MCQ, fetch options
        if question["question_type"] == "mcq":
            options_result = supabase_client.table("mcq_options").select(
                "*"
            ).eq("question_id", question_id).order("option_order").execute()
            question["options"] = options_result.data
        
        return {
            "success": True,
            "question": question
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/priority/high")
async def get_high_priority_questions(user_id: str, limit: int = 50):
    """Get high-priority questions across all chapters"""
    try:
        result = supabase_client.table("questions").select(
            "*"
        ).eq("user_id", user_id).in_(
            "priority", ["high", "critical"]
        ).order("exam_likelihood", desc=True).limit(limit).execute()
        
        return {
            "success": True,
            "questions": result.data
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
