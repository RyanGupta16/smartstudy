/**
 * API Client for Backend Communication
 * Handles all API calls to FastAPI backend
 */

// Hardcoded for development - backend always runs on port 8000
const API_URL = 'http://localhost:8000'

/**
 * Generic API call handler
 */
async function apiCall(endpoint, options = {}) {
  try {
    const url = `${API_URL}${endpoint}`
    const response = await fetch(url, {
      ...options,
      headers: {
        'Content-Type': 'application/json',
        ...options.headers,
      },
    })
    
    const data = await response.json()
    
    if (!response.ok) {
      throw new Error(data.message || data.detail || 'API request failed')
    }
    
    return { data, error: null }
  } catch (error) {
    return { data: null, error: error.message }
  }
}

/**
 * Upload PDF document
 */
export async function uploadDocument(file, title, description, userId) {
  const formData = new FormData()
  formData.append('file', file)
  
  const params = new URLSearchParams({
    user_id: userId,
    ...(title && { title }),
    ...(description && { description }),
  })
  
  try {
    const response = await fetch(`${API_URL}/api/documents/upload?${params}`, {
      method: 'POST',
      body: formData,
    })
    
    const data = await response.json()
    
    if (!response.ok) {
      throw new Error(data.detail || 'Upload failed')
    }
    
    return { data, error: null }
  } catch (error) {
    return { data: null, error: error.message }
  }
}

/**
 * Get list of user's documents
 */
export async function getDocuments(userId) {
  return apiCall(`/api/documents/list?user_id=${userId}`)
}

/**
 * Get document by ID
 */
export async function getDocument(documentId, userId) {
  return apiCall(`/api/documents/${documentId}?user_id=${userId}`)
}

/**
 * Delete document
 */
export async function deleteDocument(documentId, userId) {
  return apiCall(`/api/documents/${documentId}?user_id=${userId}`, {
    method: 'DELETE',
  })
}

/**
 * Get document processing status
 */
export async function getDocumentStatus(documentId, userId) {
  return apiCall(`/api/documents/${documentId}/status?user_id=${userId}`)
}

/**
 * Get chapters for a document
 */
export async function getChapters(documentId, userId) {
  return apiCall(`/api/chapters/document/${documentId}?user_id=${userId}`)
}

/**
 * Get chapter by ID
 */
export async function getChapter(chapterId, userId) {
  return apiCall(`/api/chapters/${chapterId}?user_id=${userId}`)
}

/**
 * Get notes for a chapter
 */
export async function getNotes(chapterId, userId) {
  return apiCall(`/api/notes/chapter/${chapterId}?user_id=${userId}`)
}

/**
 * Get questions for a chapter
 */
export async function getQuestions(chapterId, userId, filters = {}) {
  const params = new URLSearchParams({
    user_id: userId,
    ...filters,
  })
  return apiCall(`/api/questions/chapter/${chapterId}?${params}`)
}

/**
 * Get high-priority questions
 */
export async function getHighPriorityQuestions(userId, limit = 50) {
  return apiCall(`/api/questions/priority/high?user_id=${userId}&limit=${limit}`)
}

/**
 * Get quizzes for a chapter
 */
export async function getQuizzes(chapterId, userId) {
  return apiCall(`/api/quizzes/chapter/${chapterId}?user_id=${userId}`)
}

/**
 * Get quiz by ID
 */
export async function getQuiz(quizId, userId) {
  return apiCall(`/api/quizzes/${quizId}?user_id=${userId}`)
}

/**
 * Submit quiz attempt
 */
export async function submitQuizAttempt(quizId, userId, answers, timeTaken) {
  return apiCall(`/api/quizzes/${quizId}/attempt?user_id=${userId}`, {
    method: 'POST',
    body: JSON.stringify({
      quiz_id: quizId,
      answers,
      time_taken_seconds: timeTaken,
    }),
  })
}

/**
 * Get flashcards for a chapter
 */
export async function getFlashcards(chapterId, userId) {
  return apiCall(`/api/flashcards/chapter/${chapterId}?user_id=${userId}`)
}

/**
 * Get due flashcards for review
 */
export async function getDueFlashcards(userId) {
  return apiCall(`/api/flashcards/due?user_id=${userId}`)
}

/**
 * Review flashcard
 */
export async function reviewFlashcard(userId, flashcardId, difficultyRating) {
  return apiCall(`/api/flashcards/review?user_id=${userId}`, {
    method: 'POST',
    body: JSON.stringify({
      flashcard_id: flashcardId,
      difficulty_rating: difficultyRating,
    }),
  })
}

/**
 * Get flashcard statistics
 */
export async function getFlashcardStats(userId) {
  return apiCall(`/api/flashcards/stats?user_id=${userId}`)
}

/**
 * Create revision plan
 */
export async function createRevisionPlan(userId, planData) {
  return apiCall(`/api/revision/create?user_id=${userId}`, {
    method: 'POST',
    body: JSON.stringify(planData),
  })
}

/**
 * Get revision plans
 */
export async function getRevisionPlans(userId) {
  return apiCall(`/api/revision/plans?user_id=${userId}`)
}

/**
 * Get revision plan by ID
 */
export async function getRevisionPlan(planId, userId) {
  return apiCall(`/api/revision/plan/${planId}?user_id=${userId}`)
}

/**
 * Get today's revision schedule
 */
export async function getTodaySchedule(userId) {
  return apiCall(`/api/revision/today?user_id=${userId}`)
}

/**
 * Mark schedule item as complete
 */
export async function completeScheduleItem(scheduleId, userId, notes = '') {
  return apiCall(`/api/revision/schedule/${scheduleId}/complete?user_id=${userId}&notes=${notes}`, {
    method: 'PUT',
  })
}

/**
 * Get revision progress
 */
export async function getRevisionProgress(userId) {
  return apiCall(`/api/revision/progress?user_id=${userId}`)
}
