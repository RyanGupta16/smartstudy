"""
Flashcards API Routes
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from datetime import datetime, timedelta
from app.core.supabase import supabase_client

router = APIRouter()


class FlashcardReviewRequest(BaseModel):
    flashcard_id: str
    difficulty_rating: int  # 1-5, how difficult was it


@router.get("/chapter/{chapter_id}")
async def get_flashcards_by_chapter(chapter_id: str, user_id: str):
    """Get all flashcards for a chapter"""
    try:
        result = supabase_client.table("flashcards").select(
            "*"
        ).eq("chapter_id", chapter_id).eq(
            "user_id", user_id
        ).order("priority", desc=True).execute()
        
        return {
            "success": True,
            "flashcards": result.data
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/due")
async def get_due_flashcards(user_id: str):
    """Get flashcards due for review (spaced repetition)"""
    try:
        now = datetime.utcnow().isoformat()
        
        result = supabase_client.table("flashcards").select(
            "*"
        ).eq("user_id", user_id).or_(
            f"next_review_at.is.null,next_review_at.lte.{now}"
        ).order("priority", desc=True).limit(20).execute()
        
        return {
            "success": True,
            "flashcards": result.data,
            "count": len(result.data)
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/review")
async def review_flashcard(user_id: str, review_data: FlashcardReviewRequest):
    """Mark flashcard as reviewed and update spaced repetition schedule"""
    try:
        flashcard_id = review_data.flashcard_id
        difficulty = review_data.difficulty_rating
        
        # Get current flashcard
        result = supabase_client.table("flashcards").select(
            "*"
        ).eq("id", flashcard_id).eq("user_id", user_id).execute()
        
        if not result.data:
            raise HTTPException(status_code=404, detail="Flashcard not found")
        
        flashcard = result.data[0]
        current_mastery = flashcard.get("mastery_level", 0)
        review_count = flashcard.get("review_count", 0)
        
        # Update mastery level based on difficulty
        # Easy (1-2): increase mastery
        # Medium (3): maintain
        # Hard (4-5): decrease mastery
        if difficulty <= 2:
            new_mastery = min(current_mastery + 1, 5)
        elif difficulty == 3:
            new_mastery = current_mastery
        else:
            new_mastery = max(current_mastery - 1, 0)
        
        # Calculate next review date based on mastery level
        # Higher mastery = longer interval
        intervals = {
            0: 1,   # 1 day
            1: 3,   # 3 days
            2: 7,   # 1 week
            3: 14,  # 2 weeks
            4: 30,  # 1 month
            5: 60   # 2 months
        }
        
        next_review = datetime.utcnow() + timedelta(days=intervals[new_mastery])
        
        # Update flashcard
        update_result = supabase_client.table("flashcards").update({
            "mastery_level": new_mastery,
            "review_count": review_count + 1,
            "last_reviewed_at": datetime.utcnow().isoformat(),
            "next_review_at": next_review.isoformat()
        }).eq("id", flashcard_id).eq("user_id", user_id).execute()
        
        return {
            "success": True,
            "flashcard": update_result.data[0],
            "next_review_date": next_review.isoformat()
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/stats")
async def get_flashcard_stats(user_id: str):
    """Get flashcard review statistics"""
    try:
        # Total flashcards
        total = supabase_client.table("flashcards").select(
            "id", count="exact"
        ).eq("user_id", user_id).execute()
        
        # Mastered (level 4-5)
        mastered = supabase_client.table("flashcards").select(
            "id", count="exact"
        ).eq("user_id", user_id).gte("mastery_level", 4).execute()
        
        # Due for review
        now = datetime.utcnow().isoformat()
        due = supabase_client.table("flashcards").select(
            "id", count="exact"
        ).eq("user_id", user_id).or_(
            f"next_review_at.is.null,next_review_at.lte.{now}"
        ).execute()
        
        return {
            "success": True,
            "stats": {
                "total_flashcards": total.count,
                "mastered_flashcards": mastered.count,
                "due_for_review": due.count,
                "mastery_percentage": (mastered.count / total.count * 100) if total.count > 0 else 0
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
