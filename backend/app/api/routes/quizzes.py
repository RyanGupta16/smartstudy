"""
Quizzes API Routes
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Dict
from datetime import datetime
from app.core.supabase import supabase_client

router = APIRouter()


class QuizAttemptRequest(BaseModel):
    quiz_id: str
    answers: List[Dict]  # [{"question_id": "...", "selected_option_id": "..."}]
    time_taken_seconds: int


@router.get("/chapter/{chapter_id}")
async def get_quizzes_by_chapter(chapter_id: str, user_id: str):
    """Get all quizzes for a chapter"""
    try:
        result = supabase_client.table("quizzes").select(
            "*"
        ).eq("chapter_id", chapter_id).eq("user_id", user_id).execute()
        
        return {
            "success": True,
            "quizzes": result.data
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{quiz_id}")
async def get_quiz(quiz_id: str, user_id: str):
    """Get quiz with questions"""
    try:
        # Get quiz
        quiz_result = supabase_client.table("quizzes").select(
            "*"
        ).eq("id", quiz_id).eq("user_id", user_id).execute()
        
        if not quiz_result.data:
            raise HTTPException(status_code=404, detail="Quiz not found")
        
        quiz = quiz_result.data[0]
        
        # Get quiz questions
        questions_result = supabase_client.table("quiz_questions").select(
            "*, questions(*)"
        ).eq("quiz_id", quiz_id).order("order_index").execute()
        
        # For each MCQ, get options
        for item in questions_result.data:
            question = item["questions"]
            if question["question_type"] == "mcq":
                options_result = supabase_client.table("mcq_options").select(
                    "*"
                ).eq("question_id", question["id"]).order("option_order").execute()
                question["options"] = options_result.data
        
        quiz["questions"] = [item["questions"] for item in questions_result.data]
        
        return {
            "success": True,
            "quiz": quiz
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/{quiz_id}/attempt")
async def submit_quiz_attempt(
    quiz_id: str, 
    user_id: str, 
    attempt_data: QuizAttemptRequest
):
    """Submit a quiz attempt and calculate score"""
    try:
        # Get quiz questions with correct answers
        questions_result = supabase_client.table("quiz_questions").select(
            "question_id"
        ).eq("quiz_id", quiz_id).execute()
        
        question_ids = [q["question_id"] for q in questions_result.data]
        
        # Calculate score
        correct_count = 0
        answers_with_results = []
        
        for answer in attempt_data.answers:
            question_id = answer["question_id"]
            selected_option_id = answer.get("selected_option_id")
            
            # Get correct option
            correct_option = supabase_client.table("mcq_options").select(
                "*"
            ).eq("question_id", question_id).eq("is_correct", True).execute()
            
            is_correct = False
            if correct_option.data and selected_option_id:
                is_correct = correct_option.data[0]["id"] == selected_option_id
            
            if is_correct:
                correct_count += 1
            
            answers_with_results.append({
                "question_id": question_id,
                "selected_option_id": selected_option_id,
                "is_correct": is_correct
            })
        
        total_questions = len(question_ids)
        score = (correct_count / total_questions * 100) if total_questions > 0 else 0
        
        # Save attempt
        attempt_result = supabase_client.table("quiz_attempts").insert({
            "quiz_id": quiz_id,
            "user_id": user_id,
            "score": score,
            "total_questions": total_questions,
            "correct_answers": correct_count,
            "time_taken_seconds": attempt_data.time_taken_seconds,
            "answers": answers_with_results,
            "completed_at": datetime.utcnow().isoformat()
        }).execute()
        
        return {
            "success": True,
            "attempt": attempt_result.data[0],
            "score": score,
            "correct_answers": correct_count,
            "total_questions": total_questions
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{quiz_id}/attempts")
async def get_quiz_attempts(quiz_id: str, user_id: str):
    """Get all attempts for a quiz"""
    try:
        result = supabase_client.table("quiz_attempts").select(
            "*"
        ).eq("quiz_id", quiz_id).eq(
            "user_id", user_id
        ).order("created_at", desc=True).execute()
        
        return {
            "success": True,
            "attempts": result.data
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
