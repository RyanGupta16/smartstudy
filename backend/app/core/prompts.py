"""
AI Prompt Templates for Exam-Focused Content Generation
All prompts are designed to generate exam-relevant content from uploaded PDFs
"""


class PromptTemplates:
    """Collection of AI prompts for different content types"""
    
    @staticmethod
    def generate_notes_prompt(chapter_text: str, chapter_title: str) -> str:
        """Prompt for generating structured exam-focused notes"""
        return f"""You are an expert educator creating exam-focused study notes. Your task is to analyze the following chapter and create comprehensive, exam-oriented notes.

CHAPTER TITLE: {chapter_title}

CHAPTER CONTENT:
{chapter_text}

INSTRUCTIONS:
1. Extract and organize the key concepts in a structured format
2. Focus on exam-relevant information (definitions, formulas, theorems, important facts)
3. Highlight topics that are frequently asked in exams
4. Use clear headings and bullet points
5. Include examples where relevant
6. Mark critical/high-priority topics with [HIGH PRIORITY] tag
7. Add "Exam Tips" section with strategic advice
8. Include all important formulas and equations
9. Do NOT add information not present in the source text
10. Structure notes in a hierarchical manner

FORMAT YOUR RESPONSE AS MARKDOWN with the following structure:

# [Chapter Title]

## Key Concepts
- List main concepts with brief explanations

## Detailed Notes
### [Topic 1]
- Important points
- Definitions
- Examples

### [Topic 2]
- [Continue similarly]

## Important Formulas
- List all formulas with explanations

## High Priority Topics
- Topics most likely to appear in exams

## Common Exam Questions
- List types of questions typically asked on this chapter

## Exam Tips
- Strategic advice for exam preparation

Generate comprehensive, well-structured notes now:"""

    @staticmethod
    def generate_questions_prompt(chapter_text: str, chapter_title: str, marks: int) -> str:
        """Prompt for generating exam questions"""
        mark_type = "short answer" if marks == 2 else "medium length" if marks == 5 else "long answer"
        
        return f"""You are an expert exam question creator. Generate high-quality {marks}-mark {mark_type} questions based on the following chapter.

CHAPTER TITLE: {chapter_title}

CHAPTER CONTENT:
{chapter_text}

INSTRUCTIONS:
1. Generate 10 diverse questions worth {marks} marks each
2. Questions must be answerable ONLY from the provided chapter content
3. Cover different topics/sections from the chapter
4. Include a mix of:
   - Conceptual understanding questions
   - Application-based questions
   - Analytical questions
   - {"Numerical problems" if "formula" in chapter_text.lower() or "equation" in chapter_text.lower() else "Theory questions"}
5. For each question, provide:
   - The question text
   - Model answer (detailed, worth {marks} marks)
   - Difficulty level (1-5)
   - Priority level (low/medium/high/critical)
   - Exam likelihood score (1-10, how likely to appear in exam)
   - Hints (2-3 hints to help solve)
   - Source section (which part of chapter)

FORMAT AS JSON:
{{
  "questions": [
    {{
      "question_text": "...",
      "marks": {marks},
      "answer": "Detailed model answer here...",
      "hints": ["Hint 1", "Hint 2", "Hint 3"],
      "difficulty_level": 3,
      "priority": "high",
      "exam_likelihood": 8,
      "source_section": "Introduction to...",
      "explanation": "Why this answer is correct..."
    }}
  ]
}}

Generate the questions now:"""

    @staticmethod
    def generate_mcq_prompt(chapter_text: str, chapter_title: str, num_questions: int = 15) -> str:
        """Prompt for generating MCQ questions"""
        return f"""You are an expert MCQ question creator. Generate {num_questions} multiple-choice questions based on the following chapter.

CHAPTER TITLE: {chapter_title}

CHAPTER CONTENT:
{chapter_text}

INSTRUCTIONS:
1. Create {num_questions} MCQ questions
2. Each question must have exactly 4 options (A, B, C, D)
3. Only ONE option should be correct
4. Questions should test understanding, not just memorization
5. Cover different topics from the chapter
6. All questions and answers must be based ONLY on the provided content
7. Make distractors (wrong options) plausible but clearly incorrect
8. Provide explanation for correct answer
9. Vary difficulty levels (easy, medium, hard)

FORMAT AS JSON:
{{
  "mcqs": [
    {{
      "question_text": "What is...?",
      "options": [
        {{"text": "Option A", "is_correct": false, "explanation": "Why wrong"}},
        {{"text": "Option B", "is_correct": true, "explanation": "Why correct"}},
        {{"text": "Option C", "is_correct": false, "explanation": "Why wrong"}},
        {{"text": "Option D", "is_correct": false, "explanation": "Why wrong"}}
      ],
      "difficulty_level": 2,
      "priority": "medium",
      "source_section": "Section name"
    }}
  ]
}}

Generate the MCQs now:"""

    @staticmethod
    def generate_flashcards_prompt(chapter_text: str, chapter_title: str, num_cards: int = 20) -> str:
        """Prompt for generating flashcards"""
        return f"""You are creating flashcards for spaced repetition learning. Generate {num_cards} flashcards from the following chapter.

CHAPTER TITLE: {chapter_title}

CHAPTER CONTENT:
{chapter_text}

INSTRUCTIONS:
1. Create {num_cards} flashcards covering key concepts
2. Front: Question, term, or prompt (concise)
3. Back: Answer, definition, or explanation (clear and complete)
4. Include a mix of:
   - Definition cards (terms and definitions)
   - Concept cards (explain concepts)
   - Formula cards (formulas with explanations)
   - Application cards (how to apply knowledge)
5. Prioritize exam-relevant information
6. Keep front text concise (1-2 sentences)
7. Make back text comprehensive but not too long
8. Add hints where helpful
9. Tag by topic

FORMAT AS JSON:
{{
  "flashcards": [
    {{
      "front": "What is the definition of...?",
      "back": "The definition is... [clear explanation]",
      "hint": "Think about... [helpful hint]",
      "priority": "high",
      "tags": ["definitions", "chapter1"]
    }}
  ]
}}

Generate the flashcards now:"""

    @staticmethod
    def generate_summary_prompt(chapter_text: str) -> str:
        """Prompt for generating chapter summary"""
        return f"""Provide a concise 3-4 sentence summary of the following chapter content:

{chapter_text}

Focus on the main topics and key takeaways. Make it exam-relevant."""

    @staticmethod
    def extract_key_concepts_prompt(chapter_text: str) -> str:
        """Prompt for extracting key concepts"""
        return f"""Extract 10-15 key concepts/terms from the following text that are most important for exam preparation.

{chapter_text}

Return as a JSON array of objects with 'term' and 'brief_definition' fields."""

    @staticmethod
    def identify_exam_topics_prompt(chapter_text: str) -> str:
        """Prompt for identifying high-priority exam topics"""
        return f"""Analyze the following chapter and identify topics most likely to appear in exams.

{chapter_text}

Rate each topic's exam likelihood (1-10) and priority (low/medium/high/critical).
Focus on: frequently tested concepts, fundamental principles, important theorems/formulas, common application areas.

Return as JSON array with 'topic', 'exam_likelihood', 'priority', and 'reasoning' fields."""

    @staticmethod
    def generate_revision_tips_prompt(chapter_text: str, chapter_title: str) -> str:
        """Prompt for generating revision strategy"""
        return f"""Based on this chapter, provide strategic revision tips for exam preparation.

CHAPTER: {chapter_title}

CONTENT:
{chapter_text}

Provide:
1. What to prioritize (3-5 points)
2. Common mistakes to avoid (3-5 points)
3. Quick revision checklist (5-7 items)
4. Time allocation suggestion
5. Connection to other topics (if any)

Format as structured text."""


# Export singleton instance
prompt_templates = PromptTemplates()
