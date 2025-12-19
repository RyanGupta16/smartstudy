"""
Chapters API Routes
"""

from fastapi import APIRouter, HTTPException
from app.core.supabase import supabase_client

router = APIRouter()


@router.get("/document/{document_id}")
async def get_chapters_by_document(document_id: str, user_id: str):
    """Get all chapters for a document"""
    try:
        result = supabase_client.table("chapters").select(
            "*"
        ).eq("document_id", document_id).eq(
            "user_id", user_id
        ).order("chapter_number").execute()
        
        return {
            "success": True,
            "chapters": result.data
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{chapter_id}")
async def get_chapter(chapter_id: str, user_id: str):
    """Get chapter details"""
    try:
        result = supabase_client.table("chapters").select(
            "*"
        ).eq("id", chapter_id).eq("user_id", user_id).execute()
        
        if not result.data:
            raise HTTPException(status_code=404, detail="Chapter not found")
        
        return {
            "success": True,
            "chapter": result.data[0]
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
