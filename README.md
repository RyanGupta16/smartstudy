# 🎓 SmartExamPrep - AI-Powered Exam Preparation Platform

An intelligent exam preparation platform that transforms your study materials (PDFs, notes, PPTs) into structured notes, practice questions, quizzes, and flashcards using AI.

## 🏗️ Architecture

- **Frontend**: Next.js 14 (JavaScript, App Router) + Tailwind CSS
- **Backend**: Python FastAPI (Async REST APIs)
- **Database**: Supabase (PostgreSQL with RLS)
- **Auth**: Supabase Authentication
- **Storage**: Supabase Storage (PDF files)
- **AI/ML**: OpenAI GPT-4, pdfplumber, FAISS embeddings
- **Payments**: Stripe subscriptions

## 📁 Project Structure

```
smart-exam-prep/
├── frontend/                 # Next.js application
│   ├── app/                 # App Router pages
│   ├── components/          # React components
│   ├── lib/                 # Utilities and Supabase client
│   ├── public/              # Static assets
│   └── package.json
├── backend/                 # FastAPI application
│   ├── app/
│   │   ├── api/            # API endpoints
│   │   ├── services/       # Business logic
│   │   ├── models/         # Data models
│   │   └── core/           # Config and utilities
│   ├── requirements.txt
│   └── main.py
└── supabase/               # Database schema
    └── schema.sql          # SQL migrations
```

## 🚀 Quick Start

### Prerequisites

- Node.js 18+
- Python 3.10+
- Supabase account
- OpenAI API key
- Stripe account

### 1. Setup Supabase

1. Create a new Supabase project at https://supabase.com
2. Run the SQL schema from `supabase/schema.sql`
3. Enable Storage bucket for PDFs
4. Copy your project URL and anon key

### 2. Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env with your API keys

# Run the server
uvicorn app.main:app --reload --port 8000
```

### 3. Frontend Setup

```bash
cd frontend
npm install

# Create .env.local file
cp .env.example .env.local
# Edit .env.local with your Supabase credentials

# Run the development server
npm run dev
```

Visit http://localhost:3000

## 🔑 Environment Variables

### Backend (.env)

```env
SUPABASE_URL=your_supabase_url
SUPABASE_SERVICE_KEY=your_service_key
OPENAI_API_KEY=your_openai_key
STRIPE_SECRET_KEY=your_stripe_secret
STRIPE_WEBHOOK_SECRET=your_webhook_secret
```

### Frontend (.env.local)

```env
NEXT_PUBLIC_SUPABASE_URL=your_supabase_url
NEXT_PUBLIC_SUPABASE_ANON_KEY=your_anon_key
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_STRIPE_PUBLIC_KEY=your_stripe_public_key
```

## 📦 Features

- ✅ PDF Upload & Processing
- ✅ AI-Generated Exam Notes
- ✅ Practice Questions (2/5/10 marks)
- ✅ MCQ Quizzes
- ✅ Flashcards
- ✅ Revision Planner
- ✅ Progress Tracking
- ✅ Stripe Subscriptions
- ✅ User Authentication

## 🎯 Usage Flow

1. **Sign Up**: Create an account
2. **Upload**: Upload your chapter PDFs
3. **Process**: AI analyzes and generates study materials
4. **Study**: Access notes, questions, quizzes, flashcards
5. **Plan**: Set exam date and get revision schedule
6. **Track**: Monitor your preparation progress

## 💰 Subscription Tiers

**Free Tier**:
- 3 PDF uploads per week
- Basic notes generation
- 10 questions per chapter

**Pro Tier** ($9.99/month):
- Unlimited PDF uploads
- Advanced AI analysis
- Complete question bank
- Priority processing
- Revision planner

## 🚀 Deployment

### Frontend (Vercel)

```bash
cd frontend
vercel deploy --prod
```

### Backend (Railway/Render)

```bash
cd backend
# Follow your platform's deployment guide
# Set environment variables in dashboard
```

### Database (Supabase)

- Already hosted on Supabase cloud
- Configure production connection strings

## 🔒 Security

- Row Level Security (RLS) on all tables
- JWT-based authentication
- Signed URLs for file access
- API rate limiting
- Input validation and sanitization

## 📄 License

MIT License - See LICENSE file

## 🤝 Contributing

This is a starter template. Contributions welcome!

## ⚠️ Important Notes

- This platform is for **ethical exam preparation** only
- Does NOT provide answers to active exams
- Uses ONLY user-uploaded content
- No copyrighted material generation
- Complies with educational fair use policies

## 📧 Support

For issues and questions, please open a GitHub issue.

---

Built with ❤️ for students preparing for exams
