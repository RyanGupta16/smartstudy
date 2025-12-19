"""
Notes API Routes
"""

from fastapi import APIRouter, HTTPException
from app.core.supabase import supabase_client

router = APIRouter()


@router.get("/chapter/{chapter_id}")
async def get_notes_by_chapter(chapter_id: str, user_id: str):
    """Get notes for a specific chapter"""
    try:
        result = supabase_client.table("notes").select(
            "*"
        ).eq("chapter_id", chapter_id).eq("user_id", user_id).execute()
        
        if not result.data:
            return {
                "success": True,
                "notes": None,
                "message": "Notes not yet generated"
            }
        
        return {
            "success": True,
            "notes": result.data[0]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{note_id}")
async def get_note(note_id: str, user_id: str):
    """Get specific note"""
    try:
        result = supabase_client.table("notes").select(
            "*"
        ).eq("id", note_id).eq("user_id", user_id).execute()
        
        if not result.data:
            raise HTTPException(status_code=404, detail="Note not found")
        
        return {
            "success": True,
            "note": result.data[0]
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.put("/{note_id}")
async def update_note(note_id: str, user_id: str, content: str):
    """Update note content (allow manual editing)"""
    try:
        result = supabase_client.table("notes").update({
            "content": content
        }).eq("id", note_id).eq("user_id", user_id).execute()
        
        if not result.data:
            raise HTTPException(status_code=404, detail="Note not found")
        
        return {
            "success": True,
            "note": result.data[0]
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
