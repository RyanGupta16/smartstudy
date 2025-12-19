# 📡 SmartExamPrep API Documentation

Complete REST API reference for the backend service.

**Base URL**: `http://localhost:8000` (Development)  
**Production**: `https://your-backend.railway.app`

## Table of Contents
- [Authentication](#authentication)
- [Documents API](#documents-api)
- [Chapters API](#chapters-api)
- [Notes API](#notes-api)
- [Questions API](#questions-api)
- [Quizzes API](#quizzes-api)
- [Flashcards API](#flashcards-api)
- [Revision API](#revision-api)
- [Webhooks API](#webhooks-api)
- [Error Handling](#error-handling)

---

## Authentication

All API endpoints require a `user_id` parameter. In production, this should be extracted from the JWT token.

For development, pass as query parameter: `?user_id=xxx`

---

## Documents API

### Upload Document

Upload a PDF for processing.

**Endpoint**: `POST /api/documents/upload`

**Request**:
```http
POST /api/documents/upload?user_id={user_id}&title={title}&description={description}
Content-Type: multipart/form-data

file: <PDF file>
```

**Parameters**:
- `user_id` (string, required): User UUID
- `title` (string, optional): Document title
- `description` (string, optional): Document description
- `file` (file, required): PDF file (max 50MB)

**Response**:
```json
{
  "success": true,
  "message": "Document uploaded successfully. Processing started.",
  "document_id": "uuid",
  "status": "processing"
}
```

**Errors**:
- `400`: Invalid file type or size
- `403`: Upload limit reached
- `500`: Upload failed

---

### List Documents

Get all documents for a user.

**Endpoint**: `GET /api/documents/list`

**Request**:
```http
GET /api/documents/list?user_id={user_id}
```

**Response**:
```json
{
  "success": true,
  "documents": [
    {
      "id": "uuid",
      "title": "Chapter 5: Thermodynamics",
      "description": "Physics chapter",
      "file_path": "user_id/file.pdf",
      "file_size_bytes": 1048576,
      "processing_status": "completed",
      "total_pages": 15,
      "created_at": "2024-01-01T00:00:00Z",
      "processed_at": "2024-01-01T00:05:00Z"
    }
  ]
}
```

---

### Get Document

Get a specific document by ID.

**Endpoint**: `GET /api/documents/{document_id}`

**Request**:
```http
GET /api/documents/{document_id}?user_id={user_id}
```

**Response**:
```json
{
  "success": true,
  "document": {
    "id": "uuid",
    "title": "Chapter 5",
    "processing_status": "completed",
    ...
  }
}
```

**Errors**:
- `404`: Document not found
- `403`: Not authorized

---

### Get Processing Status

Check the processing status of a document.

**Endpoint**: `GET /api/documents/{document_id}/status`

**Request**:
```http
GET /api/documents/{document_id}/status?user_id={user_id}
```

**Response**:
```json
{
  "success": true,
  "status": {
    "processing_status": "completed",
    "processing_error": null,
    "processed_at": "2024-01-01T00:05:00Z"
  }
}
```

**Status Values**:
- `pending`: Queued for processing
- `processing`: Currently being processed
- `completed`: Successfully processed
- `failed`: Processing failed (check `processing_error`)

---

### Delete Document

Delete a document and all associated data.

**Endpoint**: `DELETE /api/documents/{document_id}`

**Request**:
```http
DELETE /api/documents/{document_id}?user_id={user_id}
```

**Response**:
```json
{
  "success": true,
  "message": "Document deleted successfully"
}
```

---

## Chapters API

### Get Chapters by Document

Get all chapters for a document.

**Endpoint**: `GET /api/chapters/document/{document_id}`

**Request**:
```http
GET /api/chapters/document/{document_id}?user_id={user_id}
```

**Response**:
```json
{
  "success": true,
  "chapters": [
    {
      "id": "uuid",
      "document_id": "uuid",
      "chapter_number": 1,
      "title": "Introduction",
      "word_count": 1500,
      "created_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

---

### Get Chapter

Get a specific chapter with full text.

**Endpoint**: `GET /api/chapters/{chapter_id}`

**Request**:
```http
GET /api/chapters/{chapter_id}?user_id={user_id}
```

**Response**:
```json
{
  "success": true,
  "chapter": {
    "id": "uuid",
    "title": "Introduction",
    "raw_text": "Full chapter text...",
    "cleaned_text": "Cleaned text...",
    "word_count": 1500
  }
}
```

---

## Notes API

### Get Notes by Chapter

Get AI-generated notes for a chapter.

**Endpoint**: `GET /api/notes/chapter/{chapter_id}`

**Request**:
```http
GET /api/notes/chapter/{chapter_id}?user_id={user_id}
```

**Response**:
```json
{
  "success": true,
  "notes": {
    "id": "uuid",
    "chapter_id": "uuid",
    "content": "# Chapter Title\n\n## Key Concepts\n...",
    "summary": "Brief summary...",
    "key_concepts": [
      {
        "term": "Thermodynamics",
        "brief_definition": "Study of heat and energy"
      }
    ],
    "exam_tips": ["Tip 1", "Tip 2"],
    "created_at": "2024-01-01T00:00:00Z"
  }
}
```

---

### Update Note

Update note content (allows manual editing).

**Endpoint**: `PUT /api/notes/{note_id}`

**Request**:
```http
PUT /api/notes/{note_id}?user_id={user_id}
Content-Type: application/json

{
  "content": "Updated markdown content..."
}
```

**Response**:
```json
{
  "success": true,
  "note": {
    "id": "uuid",
    "content": "Updated content...",
    "updated_at": "2024-01-01T01:00:00Z"
  }
}
```

---

## Questions API

### Get Questions by Chapter

Get practice questions for a chapter.

**Endpoint**: `GET /api/questions/chapter/{chapter_id}`

**Request**:
```http
GET /api/questions/chapter/{chapter_id}?user_id={user_id}&question_type={type}&marks={marks}&priority={priority}
```

**Query Parameters**:
- `question_type` (optional): `short_answer`, `long_answer`, `mcq`
- `marks` (optional): Filter by marks (2, 5, 10)
- `priority` (optional): `low`, `medium`, `high`, `critical`

**Response**:
```json
{
  "success": true,
  "questions": [
    {
      "id": "uuid",
      "question_type": "long_answer",
      "question_text": "Explain the laws of thermodynamics.",
      "marks": 10,
      "answer": "Detailed model answer...",
      "hints": ["Hint 1", "Hint 2"],
      "explanation": "Why this answer...",
      "priority": "high",
      "difficulty_level": 4,
      "exam_likelihood": 9,
      "source_section": "Introduction",
      "tags": ["thermodynamics", "laws"]
    }
  ]
}
```

For MCQ questions, includes:
```json
{
  "question_type": "mcq",
  "options": [
    {
      "id": "uuid",
      "option_text": "Option A",
      "is_correct": false,
      "explanation": "Why wrong",
      "option_order": 1
    }
  ]
}
```

---

### Get High Priority Questions

Get high-priority questions across all chapters.

**Endpoint**: `GET /api/questions/priority/high`

**Request**:
```http
GET /api/questions/priority/high?user_id={user_id}&limit=50
```

**Response**:
```json
{
  "success": true,
  "questions": [...]
}
```

---

## Quizzes API

### Get Quizzes by Chapter

Get available quizzes for a chapter.

**Endpoint**: `GET /api/quizzes/chapter/{chapter_id}`

**Request**:
```http
GET /api/quizzes/chapter/{chapter_id}?user_id={user_id}
```

**Response**:
```json
{
  "success": true,
  "quizzes": [
    {
      "id": "uuid",
      "title": "Chapter 5 Quiz",
      "description": "MCQ quiz",
      "total_questions": 10,
      "time_limit_minutes": 30,
      "passing_score_percentage": 70
    }
  ]
}
```

---

### Get Quiz with Questions

Get a quiz with all questions.

**Endpoint**: `GET /api/quizzes/{quiz_id}`

**Request**:
```http
GET /api/quizzes/{quiz_id}?user_id={user_id}
```

**Response**:
```json
{
  "success": true,
  "quiz": {
    "id": "uuid",
    "title": "Chapter 5 Quiz",
    "total_questions": 10,
    "time_limit_minutes": 30,
    "questions": [
      {
        "id": "uuid",
        "question_text": "What is...?",
        "question_type": "mcq",
        "options": [...]
      }
    ]
  }
}
```

---

### Submit Quiz Attempt

Submit quiz answers and get score.

**Endpoint**: `POST /api/quizzes/{quiz_id}/attempt`

**Request**:
```http
POST /api/quizzes/{quiz_id}/attempt?user_id={user_id}
Content-Type: application/json

{
  "quiz_id": "uuid",
  "answers": [
    {
      "question_id": "uuid",
      "selected_option_id": "uuid"
    }
  ],
  "time_taken_seconds": 1200
}
```

**Response**:
```json
{
  "success": true,
  "attempt": {
    "id": "uuid",
    "score": 85.5,
    "total_questions": 10,
    "correct_answers": 9,
    "time_taken_seconds": 1200,
    "completed_at": "2024-01-01T00:20:00Z"
  },
  "score": 85.5,
  "correct_answers": 9,
  "total_questions": 10
}
```

---

## Flashcards API

### Get Flashcards by Chapter

Get all flashcards for a chapter.

**Endpoint**: `GET /api/flashcards/chapter/{chapter_id}`

**Request**:
```http
GET /api/flashcards/chapter/{chapter_id}?user_id={user_id}
```

**Response**:
```json
{
  "success": true,
  "flashcards": [
    {
      "id": "uuid",
      "front_text": "What is entropy?",
      "back_text": "Entropy is a measure of disorder...",
      "hint": "Think about randomness",
      "priority": "high",
      "tags": ["thermodynamics", "definitions"],
      "mastery_level": 2,
      "review_count": 3,
      "next_review_at": "2024-01-05T00:00:00Z"
    }
  ]
}
```

---

### Get Due Flashcards

Get flashcards due for review (spaced repetition).

**Endpoint**: `GET /api/flashcards/due`

**Request**:
```http
GET /api/flashcards/due?user_id={user_id}
```

**Response**:
```json
{
  "success": true,
  "flashcards": [...],
  "count": 15
}
```

---

### Review Flashcard

Mark a flashcard as reviewed and update schedule.

**Endpoint**: `POST /api/flashcards/review`

**Request**:
```http
POST /api/flashcards/review?user_id={user_id}
Content-Type: application/json

{
  "flashcard_id": "uuid",
  "difficulty_rating": 3
}
```

**Difficulty Ratings**:
- `1`: Very easy
- `2`: Easy
- `3`: Medium
- `4`: Hard
- `5`: Very hard

**Response**:
```json
{
  "success": true,
  "flashcard": {
    "id": "uuid",
    "mastery_level": 3,
    "review_count": 4,
    "last_reviewed_at": "2024-01-01T00:00:00Z",
    "next_review_at": "2024-01-08T00:00:00Z"
  },
  "next_review_date": "2024-01-08T00:00:00Z"
}
```

---

### Get Flashcard Statistics

Get overview of flashcard progress.

**Endpoint**: `GET /api/flashcards/stats`

**Request**:
```http
GET /api/flashcards/stats?user_id={user_id}
```

**Response**:
```json
{
  "success": true,
  "stats": {
    "total_flashcards": 150,
    "mastered_flashcards": 45,
    "due_for_review": 12,
    "mastery_percentage": 30.0
  }
}
```

---

## Revision API

### Create Revision Plan

Create a personalized revision schedule.

**Endpoint**: `POST /api/revision/create`

**Request**:
```http
POST /api/revision/create?user_id={user_id}
Content-Type: application/json

{
  "title": "Final Exam Preparation",
  "exam_date": "2024-06-15",
  "chapter_ids": ["uuid1", "uuid2", "uuid3"],
  "daily_goal_hours": 3.0
}
```

**Response**:
```json
{
  "success": true,
  "plan_id": "uuid",
  "message": "Revision plan created with 15 scheduled items",
  "days_until_exam": 45
}
```

---

### Get Revision Plans

Get all revision plans for a user.

**Endpoint**: `GET /api/revision/plans`

**Request**:
```http
GET /api/revision/plans?user_id={user_id}
```

**Response**:
```json
{
  "success": true,
  "plans": [
    {
      "id": "uuid",
      "title": "Final Exam Preparation",
      "exam_date": "2024-06-15",
      "total_chapters": 10,
      "completed_chapters": 3,
      "daily_goal_hours": 3.0,
      "is_active": true
    }
  ]
}
```

---

### Get Today's Schedule

Get today's revision schedule.

**Endpoint**: `GET /api/revision/today`

**Request**:
```http
GET /api/revision/today?user_id={user_id}
```

**Response**:
```json
{
  "success": true,
  "schedule": [
    {
      "id": "uuid",
      "chapter_id": "uuid",
      "scheduled_date": "2024-01-01",
      "estimated_hours": 2.5,
      "completed": false,
      "chapters": {
        "id": "uuid",
        "title": "Thermodynamics",
        "chapter_number": 5
      }
    }
  ],
  "date": "2024-01-01"
}
```

---

### Mark Schedule Item Complete

Mark a revision schedule item as completed.

**Endpoint**: `PUT /api/revision/schedule/{schedule_id}/complete`

**Request**:
```http
PUT /api/revision/schedule/{schedule_id}/complete?user_id={user_id}&notes=Optional notes
```

**Response**:
```json
{
  "success": true,
  "schedule_item": {
    "id": "uuid",
    "completed": true,
    "completed_at": "2024-01-01T15:30:00Z",
    "notes": "Reviewed all key concepts"
  }
}
```

---

### Get Revision Progress

Get overall revision progress.

**Endpoint**: `GET /api/revision/progress`

**Request**:
```http
GET /api/revision/progress?user_id={user_id}
```

**Response**:
```json
{
  "success": true,
  "progress": [
    {
      "plan_id": "uuid",
      "title": "Final Exam Preparation",
      "exam_date": "2024-06-15",
      "days_remaining": 45,
      "total_chapters": 10,
      "completed_chapters": 3,
      "progress_percentage": 30.0
    }
  ]
}
```

---

## Webhooks API

### Stripe Webhook

Receive Stripe events.

**Endpoint**: `POST /api/webhooks/stripe`

**Headers**:
- `stripe-signature`: Webhook signature for verification

**Request**:
```http
POST /api/webhooks/stripe
stripe-signature: {signature}
Content-Type: application/json

{
  "type": "customer.subscription.created",
  "data": {...}
}
```

**Handled Events**:
- `customer.subscription.created`
- `customer.subscription.updated`
- `customer.subscription.deleted`
- `invoice.payment_succeeded`
- `invoice.payment_failed`

**Response**:
```json
{
  "success": true,
  "event_type": "customer.subscription.created"
}
```

---

## Error Handling

### Error Response Format

All errors follow this format:

```json
{
  "error": true,
  "message": "Error description",
  "status_code": 400,
  "detail": "Additional details (debug mode only)"
}
```

### HTTP Status Codes

- `200`: Success
- `400`: Bad Request (invalid input)
- `401`: Unauthorized (not authenticated)
- `403`: Forbidden (not authorized for resource)
- `404`: Not Found
- `500`: Internal Server Error

### Common Error Messages

**Upload Errors**:
- "Only PDF files are allowed"
- "File too large. Maximum size is 50MB"
- "Weekly upload limit reached"

**Processing Errors**:
- "PDF extraction failed"
- "AI generation failed"
- "Document not found"

**Auth Errors**:
- "User not found"
- "Not authorized to access this resource"

---

## Rate Limiting

### Free Tier
- 3 PDF uploads per week
- Resets every 7 days
- No rate limit on reads

### Pro Tier
- Unlimited uploads
- No rate limits

---

## API Documentation

Interactive API documentation available at:
- **Swagger UI**: `http://localhost:8000/api/docs`
- **ReDoc**: `http://localhost:8000/api/redoc`

---

## Example: Complete Upload Flow

```javascript
// 1. Upload document
const formData = new FormData()
formData.append('file', pdfFile)

const response = await fetch(
  'http://localhost:8000/api/documents/upload?user_id=xxx&title=Chapter 5',
  {
    method: 'POST',
    body: formData
  }
)
const { document_id } = await response.json()

// 2. Poll for status
const checkStatus = async () => {
  const status = await fetch(
    `http://localhost:8000/api/documents/${document_id}/status?user_id=xxx`
  )
  const { status: { processing_status } } = await status.json()
  return processing_status
}

// Wait until completed
while (await checkStatus() !== 'completed') {
  await new Promise(resolve => setTimeout(resolve, 5000))
}

// 3. Get chapters
const chapters = await fetch(
  `http://localhost:8000/api/chapters/document/${document_id}?user_id=xxx`
)
const { chapters: chapterList } = await chapters.json()

// 4. Get notes for first chapter
const notes = await fetch(
  `http://localhost:8000/api/notes/chapter/${chapterList[0].id}?user_id=xxx`
)
const { notes: chapterNotes } = await notes.json()

console.log(chapterNotes.content) // Markdown notes!
```

---

**API Version**: 1.0.0  
**Last Updated**: December 2024
