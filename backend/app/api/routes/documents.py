"""
Document Upload and Management API Routes
"""

from fastapi import APIRouter, UploadFile, File, HTTPException, Depends, BackgroundTasks
from typing import List, Optional
import logging
from datetime import datetime
import uuid

from app.core.supabase import supabase_client
from app.core.config import settings
from app.services.pdf_service import pdf_service
from app.services.ai_service import ai_service

logger = logging.getLogger(__name__)

router = APIRouter()


async def process_document_background(
    document_id: str, 
    user_id: str, 
    pdf_content: bytes
):
    """
    Background task to process uploaded PDF
    
    Steps:
    1. Extract text from PDF
    2. Detect chapters
    3. Generate notes, questions, flashcards
    4. Save to database
    """
    try:
        logger.info(f"Starting background processing for document {document_id}")
        
        # Update status to processing
        supabase_client.table("documents").update({
            "processing_status": "processing"
        }).eq("id", document_id).execute()
        
        # Extract text from PDF
        extraction_result = pdf_service.extract_text_from_pdf(pdf_content)
        
        if not extraction_result["success"]:
            raise Exception(f"PDF extraction failed: {extraction_result['error']}")
        
        full_text = extraction_result["text"]
        cleaned_text = pdf_service.clean_text(full_text)
        
        # Detect chapters
        chapters_data = pdf_service.detect_chapters(
            cleaned_text, 
            extraction_result["total_pages"]
        )
        
        # Save chapters to database
        for chapter_data in chapters_data:
            chapter_text = chapter_data["text"]
            chapter_title = chapter_data["title"]
            
            # Insert chapter
            chapter_insert = supabase_client.table("chapters").insert({
                "document_id": document_id,
                "user_id": user_id,
                "chapter_number": chapter_data["number"],
                "title": chapter_title,
                "raw_text": chapter_text,
                "cleaned_text": pdf_service.clean_text(chapter_text),
                "word_count": len(chapter_text.split())
            }).execute()
            
            chapter_id = chapter_insert.data[0]["id"]
            
            # Generate notes
            logger.info(f"Generating notes for chapter {chapter_id}")
            notes_result = await ai_service.generate_notes(chapter_text, chapter_title)
            
            if notes_result["success"]:
                supabase_client.table("notes").insert({
                    "chapter_id": chapter_id,
                    "user_id": user_id,
                    "content": notes_result["content"],
                    "summary": notes_result["summary"],
                    "key_concepts": notes_result["key_concepts"]
                }).execute()
            
            # Generate questions (2, 5, 10 marks)
            for marks in [2, 5, 10]:
                logger.info(f"Generating {marks}-mark questions for chapter {chapter_id}")
                questions_result = await ai_service.generate_questions(
                    chapter_text, 
                    chapter_title, 
                    marks,
                    num_questions=5
                )
                
                if questions_result["success"]:
                    for q in questions_result["questions"]:
                        supabase_client.table("questions").insert({
                            "chapter_id": chapter_id,
                            "user_id": user_id,
                            "question_type": "short_answer" if marks == 2 else "long_answer",
                            "question_text": q["question_text"],
                            "marks": marks,
                            "answer": q["answer"],
                            "hints": q.get("hints", []),
                            "explanation": q.get("explanation", ""),
                            "priority": q.get("priority", "medium"),
                            "difficulty_level": q.get("difficulty_level", 3),
                            "source_section": q.get("source_section", ""),
                            "exam_likelihood": q.get("exam_likelihood", 5),
                            "tags": []
                        }).execute()
            
            # Generate MCQs
            logger.info(f"Generating MCQs for chapter {chapter_id}")
            mcq_result = await ai_service.generate_mcqs(chapter_text, chapter_title, 10)
            
            if mcq_result["success"]:
                for mcq in mcq_result["mcqs"]:
                    question_insert = supabase_client.table("questions").insert({
                        "chapter_id": chapter_id,
                        "user_id": user_id,
                        "question_type": "mcq",
                        "question_text": mcq["question_text"],
                        "marks": 1,
                        "priority": mcq.get("priority", "medium"),
                        "difficulty_level": mcq.get("difficulty_level", 2),
                        "source_section": mcq.get("source_section", "")
                    }).execute()
                    
                    question_id = question_insert.data[0]["id"]
                    
                    # Insert MCQ options
                    for idx, option in enumerate(mcq["options"]):
                        supabase_client.table("mcq_options").insert({
                            "question_id": question_id,
                            "option_text": option["text"],
                            "is_correct": option["is_correct"],
                            "explanation": option.get("explanation", ""),
                            "option_order": idx + 1
                        }).execute()
            
            # Generate flashcards
            logger.info(f"Generating flashcards for chapter {chapter_id}")
            flashcard_result = await ai_service.generate_flashcards(
                chapter_text, 
                chapter_title, 
                15
            )
            
            if flashcard_result["success"]:
                for card in flashcard_result["flashcards"]:
                    supabase_client.table("flashcards").insert({
                        "chapter_id": chapter_id,
                        "user_id": user_id,
                        "front_text": card["front"],
                        "back_text": card["back"],
                        "hint": card.get("hint", ""),
                        "priority": card.get("priority", "medium"),
                        "tags": card.get("tags", [])
                    }).execute()
        
        # Update document status to completed
        supabase_client.table("documents").update({
            "processing_status": "completed",
            "processed_at": datetime.utcnow().isoformat(),
            "total_pages": extraction_result["total_pages"]
        }).eq("id", document_id).execute()
        
        logger.info(f"Successfully processed document {document_id}")
        
    except Exception as e:
        logger.error(f"Document processing failed: {str(e)}", exc_info=True)
        
        # Update document status to failed
        supabase_client.table("documents").update({
            "processing_status": "failed",
            "processing_error": str(e)
        }).eq("id", document_id).execute()


@router.post("/upload")
async def upload_document(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
    title: Optional[str] = None,
    description: Optional[str] = None,
    user_id: str = None  # In production, get from JWT token
):
    """
    Upload a PDF document for processing
    
    **Note**: In production, user_id should be extracted from authenticated JWT token
    For demo, we accept it as parameter
    """
    try:
        # Validate file type
        if file.content_type != "application/pdf":
            raise HTTPException(status_code=400, detail="Only PDF files are allowed")
        
        # Read file content
        pdf_content = await file.read()
        file_size = len(pdf_content)
        
        # Check file size
        max_size = settings.MAX_FILE_SIZE_MB * 1024 * 1024
        if file_size > max_size:
            raise HTTPException(
                status_code=400, 
                detail=f"File too large. Maximum size is {settings.MAX_FILE_SIZE_MB}MB"
            )
        
        # Check user's upload limit
        profile_result = supabase_client.table("profiles").select("*").eq(
            "id", user_id
        ).execute()
        
        if not profile_result.data:
            raise HTTPException(status_code=404, detail="User not found")
        
        profile = profile_result.data[0]
        
        # Check upload limits based on subscription
        if profile["subscription_tier"] == "free":
            if profile["weekly_uploads_count"] >= settings.MAX_UPLOADS_FREE:
                raise HTTPException(
                    status_code=403,
                    detail="Weekly upload limit reached. Upgrade to Pro for unlimited uploads."
                )
        
        # Generate unique filename
        file_id = str(uuid.uuid4())
        file_extension = ".pdf"
        storage_path = f"{user_id}/{file_id}{file_extension}"
        
        # Upload to Supabase Storage
        storage_result = supabase_client.storage.from_("documents").upload(
            storage_path,
            pdf_content,
            {"content-type": "application/pdf"}
        )
        
        # Create document record
        document_data = {
            "user_id": user_id,
            "title": title or file.filename,
            "description": description,
            "file_path": storage_path,
            "file_size_bytes": file_size,
            "mime_type": "application/pdf",
            "processing_status": "pending"
        }
        
        document_result = supabase_client.table("documents").insert(
            document_data
        ).execute()
        
        document_id = document_result.data[0]["id"]
        
        # Increment upload count
        supabase_client.table("profiles").update({
            "weekly_uploads_count": profile["weekly_uploads_count"] + 1
        }).eq("id", user_id).execute()
        
        # Start background processing
        background_tasks.add_task(
            process_document_background,
            document_id,
            user_id,
            pdf_content
        )
        
        return {
            "success": True,
            "message": "Document uploaded successfully. Processing started.",
            "document_id": document_id,
            "status": "processing"
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Upload failed: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")


@router.get("/list")
async def list_documents(user_id: str):
    """List all documents for a user"""
    try:
        result = supabase_client.table("documents").select(
            "*"
        ).eq("user_id", user_id).order("created_at", desc=True).execute()
        
        return {
            "success": True,
            "documents": result.data
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{document_id}")
async def get_document(document_id: str, user_id: str):
    """Get document details"""
    try:
        result = supabase_client.table("documents").select(
            "*"
        ).eq("id", document_id).eq("user_id", user_id).execute()
        
        if not result.data:
            raise HTTPException(status_code=404, detail="Document not found")
        
        return {
            "success": True,
            "document": result.data[0]
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{document_id}")
async def delete_document(document_id: str, user_id: str):
    """Delete a document and all associated data"""
    try:
        # Get document
        doc_result = supabase_client.table("documents").select(
            "file_path"
        ).eq("id", document_id).eq("user_id", user_id).execute()
        
        if not doc_result.data:
            raise HTTPException(status_code=404, detail="Document not found")
        
        file_path = doc_result.data[0]["file_path"]
        
        # Delete from storage
        supabase_client.storage.from_("documents").remove([file_path])
        
        # Delete from database (cascades to chapters, notes, questions, etc.)
        supabase_client.table("documents").delete().eq(
            "id", document_id
        ).eq("user_id", user_id).execute()
        
        return {
            "success": True,
            "message": "Document deleted successfully"
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{document_id}/status")
async def get_processing_status(document_id: str, user_id: str):
    """Check processing status of a document"""
    try:
        result = supabase_client.table("documents").select(
            "processing_status, processing_error, processed_at"
        ).eq("id", document_id).eq("user_id", user_id).execute()
        
        if not result.data:
            raise HTTPException(status_code=404, detail="Document not found")
        
        return {
            "success": True,
            "status": result.data[0]
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
