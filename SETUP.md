# 🏁 Local Development Setup Guide

Complete guide to set up and run SmartExamPrep locally.

## Prerequisites

Install the following on your machine:

- **Node.js** 18+ ([Download](https://nodejs.org/))
- **Python** 3.10+ ([Download](https://www.python.org/downloads/))
- **Git** ([Download](https://git-scm.com/downloads))
- **Code Editor** (VS Code recommended)

## Step 1: Clone Repository

```bash
cd "c:\Users\Ryan Gupta\Desktop\STUDY TOOL"
cd smart-exam-prep
```

## Step 2: Setup Supabase

### Create Supabase Project

1. Go to [https://supabase.com](https://supabase.com)
2. Click "Start your project"
3. Create a new project:
   - Name: `smartexamprep-dev`
   - Database password: (save this!)
   - Region: (choose closest to you)

### Run Database Schema

1. Wait for project initialization (~2 min)
2. Go to **SQL Editor** in Supabase Dashboard
3. Open `supabase/schema.sql` from this project
4. Copy all content and paste in SQL Editor
5. Click **Run**
6. Verify tables created: Database > Tables

### Create Storage Bucket

1. Go to **Storage** in Supabase Dashboard
2. Click **New bucket**
3. Name: `documents`
4. Public: **OFF** (keep private)
5. Click **Create bucket**

### Get API Keys

1. Go to **Settings** > **API**
2. Copy these values (you'll need them):
   - Project URL: `https://xxxxx.supabase.co`
   - anon public key: `eyJhbG...`
   - service_role key: `eyJhbG...` (KEEP SECRET!)

## Step 3: Setup Backend

### Install Python Dependencies

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
# source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Create Environment File

Create `backend/.env`:

```env
# Supabase
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_SERVICE_KEY=your-service-role-key

# OpenAI
OPENAI_API_KEY=sk-your-openai-api-key
OPENAI_MODEL=gpt-4-turbo-preview

# Stripe (use test keys for development)
STRIPE_SECRET_KEY=sk_test_your-test-key
STRIPE_WEBHOOK_SECRET=whsec_your-webhook-secret

# App Settings
ENVIRONMENT=development
DEBUG=true
API_HOST=0.0.0.0
API_PORT=8000
CORS_ORIGINS=http://localhost:3000,http://localhost:3001

# Security
SECRET_KEY=your-super-secret-key-change-this
ALGORITHM=HS256

# Limits
MAX_UPLOADS_FREE=3
MAX_UPLOADS_PRO=999999

# File Processing
MAX_FILE_SIZE_MB=50
TEMP_UPLOAD_DIR=./temp_uploads

# AI
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
MAX_QUESTIONS_PER_CHAPTER=50
EMBEDDING_MODEL=all-MiniLM-L6-v2

# Logging
LOG_LEVEL=INFO
```

### Get OpenAI API Key

1. Go to [https://platform.openai.com](https://platform.openai.com)
2. Sign up / Log in
3. Go to API Keys
4. Create new secret key
5. Copy and add to `.env`

### Run Backend Server

```bash
# Make sure you're in backend/ directory and venv is activated
python main.py

# Or use uvicorn directly:
uvicorn app.main:app --reload --port 8000
```

Backend should now be running at `http://localhost:8000`

Test it: Open http://localhost:8000 in browser - you should see:
```json
{
  "status": "ok",
  "service": "SmartExamPrep API",
  "version": "1.0.0"
}
```

## Step 4: Setup Frontend

### Install Node Dependencies

Open a NEW terminal (keep backend running):

```bash
cd frontend

# Install dependencies
npm install
```

### Create Environment File

Create `frontend/.env.local`:

```env
NEXT_PUBLIC_SUPABASE_URL=https://your-project.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=your-anon-public-key
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_STRIPE_PUBLIC_KEY=pk_test_your-test-public-key
```

### Run Frontend Server

```bash
npm run dev
```

Frontend should now be running at `http://localhost:3000`

Open http://localhost:3000 in your browser!

## Step 5: Test the Application

### Create Test Account

1. Go to http://localhost:3000
2. Click "Get Started" or "Sign Up"
3. Fill in:
   - Name: Test User
   - Email: test@example.com
   - Password: test123456
4. Click "Create Account"

### Upload Test Document

1. After signup, you'll be redirected to dashboard
2. Click "Upload Document"
3. Upload a sample PDF (can be any educational PDF)
4. Fill in title and description
5. Click "Upload and Generate Study Materials"
6. Wait 2-5 minutes for processing

### Check Processing Status

1. Go back to Dashboard
2. Your document should show "Processing..."
3. Refresh page after a minute
4. When complete, click on document to view:
   - Generated notes
   - Practice questions
   - MCQ quizzes
   - Flashcards

## Step 6: Setup Stripe (Optional)

### Create Stripe Account

1. Go to [https://stripe.com](https://stripe.com)
2. Sign up for account
3. Use **Test Mode** for development

### Get API Keys

1. Go to Developers > API Keys
2. Copy:
   - **Publishable key**: `pk_test_...` (for frontend)
   - **Secret key**: `sk_test_...` (for backend)

### Create Products

1. Go to Products > Add Product
2. Create "SmartExamPrep Pro":
   - Name: SmartExamPrep Pro
   - Price: $9.99/month
   - Recurring: Monthly
3. Copy Price ID: `price_xxxxx`

### Setup Webhooks (for local testing)

Install Stripe CLI:
```bash
# Windows (with Chocolatey):
choco install stripe

# Mac:
brew install stripe/stripe-cli/stripe

# Or download from: https://stripe.com/docs/stripe-cli
```

Run webhook forwarding:
```bash
stripe login
stripe listen --forward-to localhost:8000/api/webhooks/stripe
```

This will give you a webhook signing secret: `whsec_...`
Add it to `backend/.env`

## Troubleshooting

### Backend Issues

**Port already in use:**
```bash
# Windows - Kill process on port 8000
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Mac/Linux
lsof -ti:8000 | xargs kill -9
```

**Module not found:**
```bash
pip install -r requirements.txt --force-reinstall
```

**Supabase connection error:**
- Check SUPABASE_URL and SUPABASE_SERVICE_KEY in `.env`
- Verify project is running in Supabase dashboard
- Check internet connection

### Frontend Issues

**Port 3000 already in use:**
```bash
# Use a different port
npm run dev -- -p 3001
```

**Module not found:**
```bash
rm -rf node_modules package-lock.json
npm install
```

**Can't connect to backend:**
- Verify backend is running on port 8000
- Check NEXT_PUBLIC_API_URL in `.env.local`
- Check CORS settings in backend

### Database Issues

**Tables not created:**
- Re-run the SQL schema in Supabase SQL Editor
- Check for any error messages in SQL output

**RLS blocking access:**
- Verify you're logged in with the correct user
- Check RLS policies in Database > Policies

### File Upload Issues

**Upload fails:**
- Check storage bucket "documents" exists
- Verify storage policies are set correctly
- Check file size (max 50MB)
- Verify user is authenticated

**PDF processing fails:**
- Check OpenAI API key is valid
- Verify you have OpenAI credits
- Check backend logs for errors

### Common Errors

**"User not found":**
- Make sure you're logged in
- Check authentication in browser DevTools > Application > Cookies

**"Weekly upload limit reached":**
- You've exceeded 3 uploads in free tier
- Either wait 7 days or manually reset in database:
  ```sql
  UPDATE profiles 
  SET weekly_uploads_count = 0 
  WHERE email = 'your@email.com';
  ```

**AI generation fails:**
- Verify OpenAI API key
- Check OpenAI account has credits
- Try with shorter/simpler document first

## Development Workflow

### Making Changes

**Backend changes:**
- FastAPI auto-reloads when you save files
- Check terminal for errors
- Test endpoints with http://localhost:8000/api/docs

**Frontend changes:**
- Next.js auto-reloads in browser
- Check browser console for errors
- Check terminal for build errors

### Testing Features

1. **Authentication:**
   - Signup: http://localhost:3000/auth/signup
   - Login: http://localhost:3000/auth/login

2. **Upload:**
   - http://localhost:3000/upload

3. **Dashboard:**
   - http://localhost:3000/dashboard

4. **API Docs:**
   - http://localhost:8000/api/docs (Swagger UI)
   - http://localhost:8000/api/redoc (ReDoc)

### Database Management

**View data in Supabase:**
1. Go to Table Editor
2. Select table (e.g., documents, notes, questions)
3. View/edit data directly

**Run SQL queries:**
1. Go to SQL Editor
2. Write queries:
   ```sql
   -- View all documents
   SELECT * FROM documents;
   
   -- View all users
   SELECT * FROM profiles;
   
   -- View processing status
   SELECT title, processing_status 
   FROM documents 
   ORDER BY created_at DESC;
   ```

### Logs

**Backend logs:**
- Check terminal where backend is running
- Logs show API requests, errors, processing status

**Frontend logs:**
- Check browser DevTools > Console
- Shows React errors, API calls, warnings

**Database logs:**
- Supabase Dashboard > Logs
- Shows queries, errors, performance

## Next Steps

Now that everything is running locally:

1. ✅ Create a test account
2. ✅ Upload a sample PDF
3. ✅ Explore generated content
4. ✅ Test flashcards and quizzes
5. ✅ Try revision planner
6. ✅ Explore the codebase
7. ✅ Make your first changes!

## Useful Commands

```bash
# Backend
cd backend
python main.py                    # Run server
pip freeze > requirements.txt     # Update dependencies
pytest                            # Run tests (if added)

# Frontend
cd frontend
npm run dev                       # Development server
npm run build                     # Production build
npm run start                     # Run production build
npm run lint                      # Check code quality

# Database
# Use Supabase Dashboard SQL Editor or:
psql postgresql://postgres:[PASSWORD]@db.[PROJECT].supabase.co:5432/postgres
```

## Resources

- **Next.js Docs:** https://nextjs.org/docs
- **FastAPI Docs:** https://fastapi.tiangolo.com
- **Supabase Docs:** https://supabase.com/docs
- **OpenAI API Docs:** https://platform.openai.com/docs
- **Stripe Docs:** https://stripe.com/docs
- **Tailwind CSS:** https://tailwindcss.com/docs

## Getting Help

If you're stuck:
1. Check error messages carefully
2. Review logs (backend terminal, browser console)
3. Search error message online
4. Check Supabase/OpenAI/Stripe status pages
5. Review the relevant documentation

---

**Happy coding!** 🚀
