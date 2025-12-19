# 🎯 SmartExamPrep - Project Structure

Complete overview of the project file structure.

```
smart-exam-prep/
│
├── README.md                      # Main project documentation
├── SETUP.md                       # Local development setup guide
├── DEPLOYMENT.md                  # Production deployment guide
├── ARCHITECTURE.md                # System architecture documentation
├── .gitignore                     # Git ignore file
│
├── frontend/                      # Next.js Frontend Application
│   ├── app/                      # Next.js App Router
│   │   ├── layout.js            # Root layout
│   │   ├── page.js              # Landing page
│   │   ├── globals.css          # Global styles
│   │   ├── auth/                # Authentication pages
│   │   │   ├── login/
│   │   │   │   └── page.js
│   │   │   └── signup/
│   │   │       └── page.js
│   │   ├── dashboard/           # Main dashboard
│   │   │   └── page.js
│   │   ├── upload/              # PDF upload page
│   │   │   └── page.js
│   │   ├── documents/           # Document management
│   │   │   ├── page.js
│   │   │   └── [id]/
│   │   │       └── page.js
│   │   ├── notes/               # Study notes viewer
│   │   │   └── [id]/
│   │   │       └── page.js
│   │   ├── questions/           # Practice questions
│   │   │   └── [id]/
│   │   │       └── page.js
│   │   ├── quizzes/             # Quiz interface
│   │   │   ├── page.js
│   │   │   └── [id]/
│   │   │       └── page.js
│   │   ├── flashcards/          # Flashcard viewer
│   │   │   └── page.js
│   │   ├── revision/            # Revision planner
│   │   │   ├── page.js
│   │   │   └── [id]/
│   │   │       └── page.js
│   │   └── settings/            # User settings
│   │       └── page.js
│   │
│   ├── components/               # Reusable React components
│   │   ├── Header.js
│   │   ├── Navigation.js
│   │   ├── DocumentCard.js
│   │   ├── FlashcardViewer.js
│   │   ├── QuizPlayer.js
│   │   ├── MarkdownRenderer.js
│   │   └── ...
│   │
│   ├── lib/                      # Utility functions
│   │   ├── supabase.js          # Supabase client & auth
│   │   ├── api.js               # Backend API client
│   │   └── utils.js             # Helper functions
│   │
│   ├── public/                   # Static assets
│   │   ├── logo.svg
│   │   ├── favicon.ico
│   │   └── images/
│   │
│   ├── package.json              # Dependencies
│   ├── next.config.js            # Next.js configuration
│   ├── tailwind.config.js        # Tailwind CSS config
│   ├── postcss.config.js         # PostCSS config
│   ├── .env.example              # Environment variables template
│   └── .env.local               # Local environment (gitignored)
│
├── backend/                      # FastAPI Backend Application
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              # App entry point (imported by main.py)
│   │   │
│   │   ├── api/                 # API routes
│   │   │   ├── __init__.py
│   │   │   └── routes/
│   │   │       ├── __init__.py
│   │   │       ├── documents.py    # Document endpoints
│   │   │       ├── chapters.py     # Chapter endpoints
│   │   │       ├── notes.py        # Notes endpoints
│   │   │       ├── questions.py    # Questions endpoints
│   │   │       ├── quizzes.py      # Quiz endpoints
│   │   │       ├── flashcards.py   # Flashcard endpoints
│   │   │       ├── revision.py     # Revision planner
│   │   │       └── webhooks.py     # Stripe webhooks
│   │   │
│   │   ├── services/            # Business logic
│   │   │   ├── __init__.py
│   │   │   ├── pdf_service.py      # PDF processing
│   │   │   ├── ai_service.py       # AI generation
│   │   │   └── payment_service.py  # Stripe integration
│   │   │
│   │   ├── core/                # Configuration
│   │   │   ├── __init__.py
│   │   │   ├── config.py           # Settings
│   │   │   ├── supabase.py         # Supabase client
│   │   │   └── prompts.py          # AI prompt templates
│   │   │
│   │   └── models/              # Data models (Pydantic)
│   │       ├── __init__.py
│   │       ├── user.py
│   │       ├── document.py
│   │       └── question.py
│   │
│   ├── tests/                   # Unit tests
│   │   ├── __init__.py
│   │   ├── test_pdf_service.py
│   │   ├── test_ai_service.py
│   │   └── test_api.py
│   │
│   ├── main.py                  # Application entry point
│   ├── requirements.txt         # Python dependencies
│   ├── .env.example             # Environment template
│   ├── .env                     # Local environment (gitignored)
│   └── temp_uploads/            # Temporary upload directory
│
├── supabase/                    # Database & Configuration
│   ├── schema.sql              # Database schema
│   ├── migrations/             # SQL migrations (optional)
│   └── functions/              # PostgreSQL functions (optional)
│
└── docs/                       # Additional documentation
    ├── api/                    # API documentation
    ├── guides/                 # User guides
    └── examples/               # Code examples
```

## Key Files Explained

### Frontend

**`app/page.js`**
- Landing page with features, pricing, CTA
- Entry point for unauthenticated users

**`app/dashboard/page.js`**
- Main dashboard after login
- Shows documents, stats, quick actions

**`lib/supabase.js`**
- Supabase client configuration
- Authentication functions
- Database helpers

**`lib/api.js`**
- Backend API client
- All API calls centralized
- Error handling

### Backend

**`main.py`**
- FastAPI application setup
- Middleware configuration
- Route registration
- Error handlers

**`app/api/routes/documents.py`**
- Document upload endpoint
- Background processing trigger
- Document CRUD operations

**`app/services/pdf_service.py`**
- PDF text extraction
- Chapter detection
- Text cleaning

**`app/services/ai_service.py`**
- OpenAI API integration
- Content generation
- Prompt management

**`app/core/prompts.py`**
- AI prompt templates
- Exam-focused instructions
- Structured output definitions

### Database

**`supabase/schema.sql`**
- Complete database schema
- All tables, columns, relationships
- Row Level Security policies
- Indexes for performance
- Triggers and functions

## File Counts

- **Frontend**: ~30 files
- **Backend**: ~25 files
- **Documentation**: 4 files
- **Configuration**: 8 files

**Total**: ~70 files (excluding node_modules, venv, etc.)

## Naming Conventions

- **Frontend files**: kebab-case or camelCase
- **Backend files**: snake_case
- **Components**: PascalCase
- **Functions**: camelCase (JS), snake_case (Python)
- **Database**: snake_case
- **Environment vars**: UPPER_SNAKE_CASE

## Tech Stack Summary

**Frontend**
- Next.js 14 (App Router)
- React 18
- Tailwind CSS
- Supabase JS Client

**Backend**
- FastAPI (Python)
- Pydantic
- OpenAI Python SDK
- pdfplumber

**Database**
- PostgreSQL (Supabase)
- Supabase Auth
- Supabase Storage

**External Services**
- OpenAI GPT-4
- Stripe Payments
- Vercel (Frontend Hosting)
- Railway/Render (Backend Hosting)

---

This structure provides:
✅ Clear separation of concerns
✅ Easy to navigate
✅ Scalable architecture
✅ Maintainable codebase
✅ Well-documented
