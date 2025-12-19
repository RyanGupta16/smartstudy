"""
AI Service for content generation using OpenAI GPT-4
Handles notes, questions, quizzes, and flashcard generation
"""

from openai import OpenAI
import json
import logging
from typing import Dict, List, Optional
from app.core.config import settings
from app.core.prompts import prompt_templates

logger = logging.getLogger(__name__)


class AIGenerationService:
    """Service for AI-powered content generation"""
    
    def __init__(self):
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = settings.OPENAI_MODEL
        self.max_tokens = 4000
        self.temperature = 0.7
    
    async def generate_completion(
        self, 
        prompt: str, 
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
        json_mode: bool = False
    ) -> str:
        """
        Generate completion using OpenAI API
        
        Args:
            prompt: The prompt to send
            temperature: Sampling temperature (0-2)
            max_tokens: Maximum tokens to generate
            json_mode: Whether to request JSON output
            
        Returns:
            Generated text response
        """
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert educator creating exam-focused study materials. Always base your responses ONLY on the provided source material. Do not add external information or make assumptions."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=temperature or self.temperature,
                max_tokens=max_tokens or self.max_tokens,
                response_format={"type": "json_object"} if json_mode else {"type": "text"}
            )
            
            content = response.choices[0].message.content
            return content.strip()
            
        except Exception as e:
            logger.error(f"OpenAI API error: {str(e)}")
            raise Exception(f"AI generation failed: {str(e)}")
    
    async def generate_notes(self, chapter_text: str, chapter_title: str) -> Dict:
        """
        Generate structured exam-focused notes
        
        Args:
            chapter_text: The chapter content
            chapter_title: Title of the chapter
            
        Returns:
            Dictionary with generated notes
        """
        try:
            prompt = prompt_templates.generate_notes_prompt(chapter_text, chapter_title)
            
            notes_content = await self.generate_completion(
                prompt,
                temperature=0.5,
                max_tokens=3000
            )
            
            # Extract key concepts (structured)
            concepts_prompt = prompt_templates.extract_key_concepts_prompt(chapter_text)
            concepts_response = await self.generate_completion(
                concepts_prompt,
                json_mode=True,
                max_tokens=1000
            )
            
            try:
                key_concepts = json.loads(concepts_response)
            except:
                key_concepts = []
            
            # Get summary
            summary_prompt = prompt_templates.generate_summary_prompt(chapter_text)
            summary = await self.generate_completion(
                summary_prompt,
                temperature=0.3,
                max_tokens=200
            )
            
            return {
                "success": True,
                "content": notes_content,
                "summary": summary,
                "key_concepts": key_concepts,
                "error": None
            }
            
        except Exception as e:
            logger.error(f"Notes generation failed: {str(e)}")
            return {
                "success": False,
                "content": "",
                "summary": "",
                "key_concepts": [],
                "error": str(e)
            }
    
    async def generate_questions(
        self, 
        chapter_text: str, 
        chapter_title: str, 
        marks: int = 5,
        num_questions: int = 10
    ) -> Dict:
        """
        Generate exam questions
        
        Args:
            chapter_text: The chapter content
            chapter_title: Title of the chapter
            marks: Question marks (2, 5, or 10)
            num_questions: Number of questions to generate
            
        Returns:
            Dictionary with generated questions
        """
        try:
            prompt = prompt_templates.generate_questions_prompt(
                chapter_text, 
                chapter_title, 
                marks
            )
            
            response = await self.generate_completion(
                prompt,
                json_mode=True,
                max_tokens=3000,
                temperature=0.7
            )
            
            questions_data = json.loads(response)
            
            return {
                "success": True,
                "questions": questions_data.get("questions", []),
                "error": None
            }
            
        except Exception as e:
            logger.error(f"Question generation failed: {str(e)}")
            return {
                "success": False,
                "questions": [],
                "error": str(e)
            }
    
    async def generate_mcqs(
        self, 
        chapter_text: str, 
        chapter_title: str,
        num_questions: int = 15
    ) -> Dict:
        """
        Generate MCQ questions
        
        Args:
            chapter_text: The chapter content
            chapter_title: Title of the chapter
            num_questions: Number of MCQs to generate
            
        Returns:
            Dictionary with generated MCQs
        """
        try:
            prompt = prompt_templates.generate_mcq_prompt(
                chapter_text, 
                chapter_title,
                num_questions
            )
            
            response = await self.generate_completion(
                prompt,
                json_mode=True,
                max_tokens=3000,
                temperature=0.6
            )
            
            mcq_data = json.loads(response)
            
            return {
                "success": True,
                "mcqs": mcq_data.get("mcqs", []),
                "error": None
            }
            
        except Exception as e:
            logger.error(f"MCQ generation failed: {str(e)}")
            return {
                "success": False,
                "mcqs": [],
                "error": str(e)
            }
    
    async def generate_flashcards(
        self, 
        chapter_text: str, 
        chapter_title: str,
        num_cards: int = 20
    ) -> Dict:
        """
        Generate flashcards for spaced repetition
        
        Args:
            chapter_text: The chapter content
            chapter_title: Title of the chapter
            num_cards: Number of flashcards to generate
            
        Returns:
            Dictionary with generated flashcards
        """
        try:
            prompt = prompt_templates.generate_flashcards_prompt(
                chapter_text, 
                chapter_title,
                num_cards
            )
            
            response = await self.generate_completion(
                prompt,
                json_mode=True,
                max_tokens=2500,
                temperature=0.6
            )
            
            flashcard_data = json.loads(response)
            
            return {
                "success": True,
                "flashcards": flashcard_data.get("flashcards", []),
                "error": None
            }
            
        except Exception as e:
            logger.error(f"Flashcard generation failed: {str(e)}")
            return {
                "success": False,
                "flashcards": [],
                "error": str(e)
            }
    
    async def identify_priority_topics(self, chapter_text: str) -> List[Dict]:
        """
        Identify high-priority exam topics
        
        Args:
            chapter_text: The chapter content
            
        Returns:
            List of topics with priority ratings
        """
        try:
            prompt = prompt_templates.identify_exam_topics_prompt(chapter_text)
            
            response = await self.generate_completion(
                prompt,
                json_mode=True,
                max_tokens=1500
            )
            
            topics_data = json.loads(response)
            return topics_data if isinstance(topics_data, list) else []
            
        except Exception as e:
            logger.error(f"Topic identification failed: {str(e)}")
            return []
    
    async def generate_revision_tips(
        self, 
        chapter_text: str, 
        chapter_title: str
    ) -> str:
        """
        Generate revision strategy and tips
        
        Args:
            chapter_text: The chapter content
            chapter_title: Title of the chapter
            
        Returns:
            Revision tips text
        """
        try:
            prompt = prompt_templates.generate_revision_tips_prompt(
                chapter_text, 
                chapter_title
            )
            
            tips = await self.generate_completion(
                prompt,
                temperature=0.5,
                max_tokens=1000
            )
            
            return tips
            
        except Exception as e:
            logger.error(f"Revision tips generation failed: {str(e)}")
            return "Error generating revision tips."


# Singleton instance
ai_service = AIGenerationService()
