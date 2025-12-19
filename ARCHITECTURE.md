# 📊 SmartExamPrep - System Architecture

Complete technical architecture documentation for the AI-powered exam preparation platform.

## Table of Contents
1. [System Overview](#system-overview)
2. [Architecture Layers](#architecture-layers)
3. [Data Flow](#data-flow)
4. [Technology Stack](#technology-stack)
5. [Database Schema](#database-schema)
6. [API Endpoints](#api-endpoints)
7. [AI Processing Pipeline](#ai-processing-pipeline)
8. [Security Architecture](#security-architecture)
9. [Scalability](#scalability)

---

## System Overview

SmartExamPrep is a full-stack web application that uses AI to transform study materials into exam-focused learning resources.

### Key Components

```
┌──────────────┐      ┌──────────────┐      ┌──────────────┐
│   Frontend   │─────▶│   Supabase   │◀────▶│   Backend    │
│   Next.js    │      │  (Database,  │      │   FastAPI    │
│              │      │   Auth,      │      │              │
│              │      │   Storage)   │      │              │
└──────────────┘      └──────────────┘      └──────┬───────┘
                                                    │
                                            ┌───────▼───────┐
                                            │   AI Layer    │
                                            │  (OpenAI GPT) │
                                            └───────────────┘
```

### Architecture Principles

- **Separation of Concerns**: Frontend, Backend, Database, AI are independent
- **API-First Design**: RESTful APIs enable easy integration
- **Event-Driven**: Async processing for long-running tasks
- **Security by Default**: RLS, JWT tokens, API key authentication
- **Scalability**: Stateless services, horizontal scaling ready
- **Maintainability**: Clear folder structure, typed interfaces

---

## Architecture Layers

### 1. Presentation Layer (Frontend)

**Technology**: Next.js 14 (JavaScript, App Router)

**Responsibilities**:
- User interface rendering
- Client-side routing
- Form validation
- API communication
- Session management
- State management

**Key Features**:
- Server-side rendering (SSR)
- Static generation where possible
- Client-side navigation
- Responsive design (Tailwind CSS)
- Progressive enhancement

**Structure**:
```
frontend/
├── app/                    # Next.js App Router
│   ├── (auth)/            # Authentication pages
│   ├── dashboard/         # Main dashboard
│   ├── upload/            # PDF upload
│   ├── documents/         # Document management
│   ├── notes/             # Study notes viewer
│   ├── questions/         # Practice questions
│   ├── quizzes/           # Quiz interface
│   ├── flashcards/        # Flashcard viewer
│   └── revision/          # Revision planner
├── components/            # Reusable components
├── lib/                   # Utilities
│   ├── supabase.js       # Supabase client
│   └── api.js            # API client
└── public/                # Static assets
```

### 2. Application Layer (Backend)

**Technology**: Python FastAPI

**Responsibilities**:
- Business logic
- API endpoints
- PDF processing
- AI orchestration
- Background tasks
- Webhook handling

**Structure**:
```
backend/
├── app/
│   ├── api/
│   │   └── routes/        # API endpoints
│   │       ├── documents.py
│   │       ├── chapters.py
│   │       ├── notes.py
│   │       ├── questions.py
│   │       ├── quizzes.py
│   │       ├── flashcards.py
│   │       ├── revision.py
│   │       └── webhooks.py
│   ├── services/          # Business logic
│   │   ├── pdf_service.py
│   │   └── ai_service.py
│   ├── core/              # Configuration
│   │   ├── config.py
│   │   ├── supabase.py
│   │   └── prompts.py
│   └── models/            # Data models (Pydantic)
└── main.py                # Application entry
```

### 3. Data Layer (Supabase)

**Technology**: PostgreSQL with Supabase extensions

**Responsibilities**:
- Data persistence
- User authentication
- File storage
- Real-time subscriptions
- Row-level security

**Key Tables**:
- `profiles` - User profiles
- `documents` - Uploaded PDFs
- `chapters` - Extracted chapters
- `notes` - AI-generated notes
- `questions` - Practice questions
- `mcq_options` - MCQ choices
- `quizzes` - Quiz collections
- `flashcards` - Study flashcards
- `revision_plans` - Study schedules
- `subscriptions` - Payment info

### 4. AI Layer

**Technology**: OpenAI GPT-4

**Responsibilities**:
- Text analysis
- Content generation
- Question creation
- Quiz generation
- Flashcard creation

---

## Data Flow

### 1. User Registration Flow

```
User → Frontend (Signup Form)
     → Supabase Auth (Create User)
     → Trigger: on_auth_user_created
     → Create Profile Record
     → Redirect to Dashboard
```

### 2. Document Upload Flow

```
1. User uploads PDF
   ↓
2. Frontend validates file
   ↓
3. POST /api/documents/upload
   ↓
4. Backend validates user limits
   ↓
5. Upload to Supabase Storage
   ↓
6. Create document record (status: pending)
   ↓
7. Start background processing
   ↓
8. Return document_id to frontend
```

### 3. PDF Processing Pipeline

```
Background Task Started
↓
1. Extract text from PDF
   - Use pdfplumber
   - Clean and normalize text
↓
2. Detect chapters
   - Pattern matching
   - Split into chapters
↓
3. For each chapter:
   ├─→ Generate Notes
   │   - Send to OpenAI
   │   - Parse and save
   ├─→ Generate Questions (2, 5, 10 marks)
   │   - Create practice questions
   │   - Save with metadata
   ├─→ Generate MCQs
   │   - Create multiple choice
   │   - Save options
   └─→ Generate Flashcards
       - Extract key concepts
       - Create Q&A pairs
↓
4. Update document status: completed
↓
5. User can now access content
```

### 4. Quiz Taking Flow

```
1. User starts quiz
   ↓
2. Frontend fetches questions
   ↓
3. User answers questions
   ↓
4. Submit answers
   ↓
5. Backend calculates score
   ↓
6. Save quiz attempt
   ↓
7. Return results to user
```

### 5. Flashcard Review Flow

```
1. User requests due flashcards
   ↓
2. Backend queries by next_review_at
   ↓
3. User reviews and rates difficulty
   ↓
4. Update mastery_level
   ↓
5. Calculate next_review_at (spaced repetition)
   ↓
6. Save and show next card
```

---

## Technology Stack

### Frontend
- **Framework**: Next.js 14 (React)
- **Language**: JavaScript
- **Styling**: Tailwind CSS
- **Icons**: React Icons
- **Markdown**: react-markdown
- **Date Utils**: date-fns

### Backend
- **Framework**: FastAPI
- **Language**: Python 3.10+
- **Async**: asyncio, aiofiles
- **HTTP**: httpx

### Database
- **Database**: PostgreSQL (Supabase)
- **ORM**: Supabase client (postgrest)
- **Auth**: Supabase Auth (JWT)
- **Storage**: Supabase Storage

### AI/ML
- **LLM**: OpenAI GPT-4
- **PDF Processing**: pdfplumber, PyPDF2
- **Text Processing**: NLTK, spaCy (optional)
- **Embeddings**: sentence-transformers
- **Vector Search**: FAISS

### Payments
- **Provider**: Stripe
- **Products**: Subscriptions
- **Webhooks**: Stripe CLI for testing

### DevOps
- **Frontend Hosting**: Vercel
- **Backend Hosting**: Railway/Render
- **Version Control**: Git/GitHub
- **CI/CD**: GitHub Actions (optional)
- **Monitoring**: Supabase Dashboard, Vercel Analytics

---

## Database Schema

### Core Entities

**profiles**
```sql
- id (UUID, PK, FK to auth.users)
- email (TEXT, UNIQUE)
- full_name (TEXT)
- subscription_tier (ENUM: free, pro)
- subscription_status (ENUM: active, canceled, past_due)
- stripe_customer_id (TEXT)
- weekly_uploads_count (INTEGER)
- created_at, updated_at (TIMESTAMPTZ)
```

**documents**
```sql
- id (UUID, PK)
- user_id (UUID, FK)
- title (TEXT)
- file_path (TEXT) -- Supabase Storage path
- file_size_bytes (BIGINT)
- processing_status (ENUM: pending, processing, completed, failed)
- total_pages (INTEGER)
- created_at, updated_at (TIMESTAMPTZ)
```

**chapters**
```sql
- id (UUID, PK)
- document_id (UUID, FK)
- user_id (UUID, FK)
- chapter_number (INTEGER)
- title (TEXT)
- raw_text (TEXT)
- cleaned_text (TEXT)
- word_count (INTEGER)
```

**notes**
```sql
- id (UUID, PK)
- chapter_id (UUID, FK)
- user_id (UUID, FK)
- content (TEXT) -- Markdown
- summary (TEXT)
- key_concepts (JSONB)
- exam_tips (JSONB)
```

**questions**
```sql
- id (UUID, PK)
- chapter_id (UUID, FK)
- question_type (ENUM: short_answer, long_answer, mcq)
- question_text (TEXT)
- marks (INTEGER)
- answer (TEXT)
- hints (JSONB)
- priority (ENUM: low, medium, high, critical)
- exam_likelihood (INTEGER) -- 1-10
```

### Relationships

```
profiles 1───▶ N documents
documents 1───▶ N chapters
chapters 1───▶ 1 notes
chapters 1───▶ N questions
chapters 1───▶ N flashcards
questions 1───▶ N mcq_options (if MCQ)
```

### Indexes

```sql
CREATE INDEX idx_documents_user_id ON documents(user_id);
CREATE INDEX idx_chapters_document_id ON chapters(document_id);
CREATE INDEX idx_questions_chapter_id ON questions(chapter_id);
CREATE INDEX idx_questions_priority ON questions(priority);
CREATE INDEX idx_flashcards_next_review ON flashcards(next_review_at);
```

---

## API Endpoints

### Authentication (Supabase)
- POST `/auth/signup` - Register new user
- POST `/auth/login` - Login user
- POST `/auth/logout` - Logout user
- GET `/auth/user` - Get current user

### Documents
- POST `/api/documents/upload` - Upload PDF
- GET `/api/documents/list` - List user's documents
- GET `/api/documents/{id}` - Get document details
- DELETE `/api/documents/{id}` - Delete document
- GET `/api/documents/{id}/status` - Check processing status

### Chapters
- GET `/api/chapters/document/{document_id}` - Get chapters
- GET `/api/chapters/{id}` - Get chapter details

### Notes
- GET `/api/notes/chapter/{chapter_id}` - Get notes
- PUT `/api/notes/{id}` - Update notes

### Questions
- GET `/api/questions/chapter/{chapter_id}` - Get questions
- GET `/api/questions/priority/high` - Get high-priority questions

### Quizzes
- GET `/api/quizzes/chapter/{chapter_id}` - Get quizzes
- GET `/api/quizzes/{id}` - Get quiz with questions
- POST `/api/quizzes/{id}/attempt` - Submit quiz attempt

### Flashcards
- GET `/api/flashcards/chapter/{chapter_id}` - Get flashcards
- GET `/api/flashcards/due` - Get due flashcards
- POST `/api/flashcards/review` - Review flashcard
- GET `/api/flashcards/stats` - Get statistics

### Revision
- POST `/api/revision/create` - Create revision plan
- GET `/api/revision/plans` - Get all plans
- GET `/api/revision/plan/{id}` - Get plan details
- GET `/api/revision/today` - Get today's schedule
- PUT `/api/revision/schedule/{id}/complete` - Mark complete

### Webhooks
- POST `/api/webhooks/stripe` - Stripe webhook handler

---

## AI Processing Pipeline

### 1. Text Extraction
```python
PDF → pdfplumber → Raw Text → Clean Text
```

### 2. Chapter Detection
```python
Text Analysis → Pattern Matching → Chapter Boundaries
```

### 3. Content Generation

**Notes Generation**:
```python
Input: Chapter Text + Title
↓
Prompt: Generate structured exam notes
↓
OpenAI GPT-4 API
↓
Output: Markdown formatted notes
↓
Parse: Extract key concepts, formulas
↓
Save: Store in database
```

**Question Generation**:
```python
For each mark type (2, 5, 10):
  Input: Chapter Text
  ↓
  Prompt: Generate {marks}-mark questions
  ↓
  OpenAI API (JSON mode)
  ↓
  Parse: Extract questions with metadata
  ↓
  Save: Store with priority, difficulty
```

**MCQ Generation**:
```python
Input: Chapter Text
↓
Prompt: Generate MCQs with 4 options
↓
OpenAI API (JSON mode)
↓
Parse: Questions + Options + Correct Answer
↓
Save: Questions + mcq_options table
```

**Flashcard Generation**:
```python
Input: Chapter Text
↓
Prompt: Generate Q&A flashcards
↓
OpenAI API (JSON mode)
↓
Parse: Front + Back + Hints
↓
Save: With spaced repetition metadata
```

### Prompt Engineering

All prompts follow these principles:
- ✅ Exam-focused (not generic summaries)
- ✅ Grounded in source material only
- ✅ Structured output (JSON where possible)
- ✅ Include metadata (priority, difficulty)
- ✅ Clear instructions to AI
- ✅ Examples in prompts

---

## Security Architecture

### Authentication
- **Method**: Supabase Auth (JWT tokens)
- **Flow**: Email/Password → JWT → Stored in httpOnly cookie
- **Session**: 7 days expiry (configurable)

### Authorization
- **Method**: Row Level Security (RLS)
- **Policy**: Users can only access their own data
- **Implementation**: PostgreSQL RLS policies

### API Security
- **CORS**: Whitelist allowed origins
- **Rate Limiting**: Per-user limits on uploads
- **Input Validation**: Pydantic models, file type checks
- **File Upload**: Size limits, type validation

### Data Security
- **Storage**: Private bucket with signed URLs
- **Database**: Encrypted at rest (Supabase)
- **Secrets**: Environment variables, never in code
- **Payment**: PCI compliant (Stripe handles cards)

### Principle of Least Privilege
- Frontend uses `anon` key (limited access)
- Backend uses `service_role` key (full access)
- RLS enforces user isolation
- API keys rotate regularly

---

## Scalability

### Horizontal Scaling

**Frontend**:
- Vercel automatically scales
- CDN distribution worldwide
- Edge functions for SSR

**Backend**:
- Stateless FastAPI instances
- Scale via Railway/Render dashboard
- Load balancer handles distribution

**Database**:
- Supabase handles connection pooling
- Read replicas for scaling reads
- Upgrade tier for more connections

### Vertical Scaling

Upgrade resources as needed:
- Database: Supabase Pro/Team tier
- Backend: Larger Railway/Render instances
- Storage: Supabase storage limits

### Performance Optimization

**Frontend**:
- Code splitting (Next.js automatic)
- Image optimization (next/image)
- Static generation where possible
- Client-side caching

**Backend**:
- Async processing for long tasks
- Connection pooling
- Query optimization with indexes
- Caching frequently accessed data

**Database**:
- Proper indexing on foreign keys
- Materialized views for complex queries
- Partitioning for large tables (future)

### Monitoring

- **Frontend**: Vercel Analytics
- **Backend**: Application logs, error tracking
- **Database**: Supabase dashboard metrics
- **API**: OpenAI usage dashboard
- **Payments**: Stripe dashboard

---

## Future Enhancements

### Phase 2
- [ ] Mobile app (React Native)
- [ ] Collaborative study groups
- [ ] AI tutoring chatbot
- [ ] Voice notes transcription
- [ ] Image OCR for handwritten notes

### Phase 3
- [ ] Adaptive learning paths
- [ ] Peer-to-peer question sharing
- [ ] Live study sessions
- [ ] Video lectures integration
- [ ] Advanced analytics dashboard

### Performance
- [ ] Redis caching layer
- [ ] Message queue (Celery/RabbitMQ)
- [ ] Background job processing
- [ ] CDN for user uploads
- [ ] GraphQL API (alternative)

---

## Contributing

This architecture is designed to be:
- **Modular**: Easy to add/remove features
- **Testable**: Clear separation of concerns
- **Maintainable**: Consistent patterns
- **Scalable**: Ready for growth

When extending the system:
1. Follow existing patterns
2. Add appropriate tests
3. Update documentation
4. Consider security implications
5. Think about scalability

---

**Architecture Version**: 1.0.0  
**Last Updated**: December 2024  
**Status**: Production Ready ✅
