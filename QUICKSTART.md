# 🎓 SmartExamPrep - Quick Start Guide

**Get your AI-powered exam prep platform running in 30 minutes!**

## What You've Got

A complete, production-ready full-stack application:

✅ **Frontend**: Next.js 14 with beautiful UI  
✅ **Backend**: FastAPI with AI processing  
✅ **Database**: Supabase with RLS security  
✅ **AI**: OpenAI GPT-4 integration  
✅ **Payments**: Stripe subscriptions  
✅ **Authentication**: Secure user auth  
✅ **Storage**: Cloud PDF storage  

## 📁 Project Structure

```
smart-exam-prep/
├── frontend/          # Next.js app (React + Tailwind)
├── backend/           # FastAPI server (Python)
├── supabase/          # Database schema (SQL)
└── docs/              # Documentation
```

## 🚀 Quick Start (3 Steps)

### Step 1: Setup Supabase (10 min)

1. **Create account**: Go to [supabase.com](https://supabase.com)
2. **New project**: Create `smartexamprep-dev`
3. **Run SQL**: Copy [supabase/schema.sql](supabase/schema.sql) into SQL Editor → Run
4. **Create storage**: Storage → New bucket → Name: `documents` (Private)
5. **Get keys**: Settings → API → Copy URL & Keys

### Step 2: Setup Backend (10 min)

```bash
cd backend

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Create .env file (use .env.example as template)
# Add your Supabase URL, service key, and OpenAI API key

# Run server
python main.py
```

Backend now running at `http://localhost:8000` ✅

### Step 3: Setup Frontend (10 min)

```bash
cd frontend

# Install dependencies
npm install

# Create .env.local (use .env.example as template)
# Add your Supabase URL, anon key, and API URL

# Run development server
npm run dev
```

Frontend now running at `http://localhost:3000` ✅

## 🎯 Test It Out

1. Open `http://localhost:3000`
2. Click "Get Started"
3. Create account
4. Upload a PDF
5. Wait 2-3 minutes for AI processing
6. Explore generated notes, questions, flashcards!

## 📚 Documentation

| Guide | Description |
|-------|-------------|
| [README.md](README.md) | Project overview & features |
| [SETUP.md](SETUP.md) | Detailed local setup guide |
| [DEPLOYMENT.md](DEPLOYMENT.md) | Production deployment guide |
| [ARCHITECTURE.md](ARCHITECTURE.md) | System architecture docs |
| [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) | File structure overview |

## 🔑 Required API Keys

You'll need accounts and API keys for:

1. **Supabase** (Free tier available)
   - Get: [supabase.com](https://supabase.com)
   - Need: Project URL, Anon Key, Service Key

2. **OpenAI** (Pay-per-use)
   - Get: [platform.openai.com](https://platform.openai.com)
   - Need: API Key (starts with `sk-`)
   - Cost: ~$0.10 per document processing

3. **Stripe** (Free test mode)
   - Get: [stripe.com](https://stripe.com)
   - Need: Public Key, Secret Key, Webhook Secret
   - Use test mode for development

## ⚙️ Environment Variables

### Backend (.env)
```env
SUPABASE_URL=https://xxxxx.supabase.co
SUPABASE_SERVICE_KEY=your-service-key
OPENAI_API_KEY=sk-your-key
STRIPE_SECRET_KEY=sk_test_your-key
STRIPE_WEBHOOK_SECRET=whsec_your-key
```

### Frontend (.env.local)
```env
NEXT_PUBLIC_SUPABASE_URL=https://xxxxx.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=your-anon-key
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_STRIPE_PUBLIC_KEY=pk_test_your-key
```

## 🌟 Features

### For Students
- 📄 Upload PDFs, PPTs, notes
- 📝 Get AI-generated exam notes
- ❓ Practice with 2/5/10 mark questions
- ✅ Take MCQ quizzes
- 🎴 Study with flashcards
- 📅 Create revision schedules
- 📊 Track study progress

### For Developers
- 🔐 Secure authentication (Supabase Auth)
- 🛡️ Row-level security (RLS)
- 🚀 Async processing
- 💳 Stripe subscriptions
- 📱 Responsive design
- 🎨 Beautiful UI (Tailwind)
- 📖 API documentation
- 🧪 Ready for testing

## 🏗️ Tech Stack

**Frontend**
- Next.js 14 (React Framework)
- Tailwind CSS (Styling)
- Supabase JS (Database Client)

**Backend**
- FastAPI (Python Framework)
- OpenAI GPT-4 (AI)
- pdfplumber (PDF Processing)

**Infrastructure**
- Supabase (Database + Auth + Storage)
- Vercel (Frontend Hosting)
- Railway/Render (Backend Hosting)
- Stripe (Payments)

## 📊 Database Schema

15 tables organized around:
- **Users**: profiles, auth
- **Content**: documents, chapters, notes
- **Learning**: questions, quizzes, flashcards
- **Planning**: revision plans, schedules
- **Business**: subscriptions, payments

All protected with Row-Level Security (RLS) policies.

## 🔒 Security Features

✅ JWT-based authentication  
✅ Row-level security (RLS)  
✅ Encrypted storage  
✅ API rate limiting  
✅ Input validation  
✅ CORS protection  
✅ Signed URLs for files  
✅ PCI-compliant payments  

## 🎨 UI Pages

- Landing Page (Marketing)
- Login / Signup
- Dashboard (Main hub)
- Upload PDF
- Document Viewer
- Notes Viewer
- Questions Bank
- Quiz Player
- Flashcard Viewer
- Revision Planner
- Settings
- Pricing

## 🔄 Workflow

```
1. Student uploads PDF
   ↓
2. Backend extracts text
   ↓
3. AI analyzes content
   ↓
4. Generate:
   - Structured notes
   - Practice questions (2, 5, 10 marks)
   - MCQ quizzes
   - Flashcards
   ↓
5. Student studies and tracks progress
```

## 💰 Monetization

**Free Tier**
- 3 PDF uploads/week
- Basic notes
- 10 questions per chapter
- Limited flashcards

**Pro Tier** ($9.99/month)
- Unlimited uploads
- Full question bank
- Revision planner
- Priority processing
- Advanced analytics

## 🚀 Deployment

### Frontend (Vercel)
```bash
cd frontend
vercel deploy --prod
```

### Backend (Railway)
1. Connect GitHub repo
2. Set environment variables
3. Auto-deploys on push

### Database (Supabase)
- Already hosted!
- Just configure connection strings

**Full deployment guide**: [DEPLOYMENT.md](DEPLOYMENT.md)

## 🐛 Troubleshooting

**Backend won't start?**
- Check Python version (3.10+)
- Verify environment variables
- Check OpenAI API key is valid

**Frontend won't connect?**
- Verify backend is running
- Check CORS settings
- Confirm API_URL is correct

**Upload fails?**
- Check storage bucket exists
- Verify storage policies
- Check file size (<50MB)

**AI processing stuck?**
- Check OpenAI API credits
- View backend logs
- Verify document_id in database

## 📞 Support

- **Issues**: Check error logs first
- **Database**: Use Supabase dashboard
- **API**: FastAPI docs at `/api/docs`
- **Questions**: Review documentation

## 📈 Scaling

Start small, grow as needed:

**Small** (0-100 users)
- Free Supabase tier
- Basic Railway/Vercel
- ~$10-20/month

**Medium** (100-1,000 users)
- Supabase Pro
- Scaled backend instances
- ~$50-100/month

**Large** (1,000+ users)
- Supabase Team
- Multiple backend instances
- Redis caching
- ~$200-500/month

## ⚖️ Legal & Ethics

This platform is for **ethical exam preparation**:

✅ DO use for studying your own materials  
✅ DO use as a learning aid  
✅ DO respect copyright laws  

❌ DON'T use for cheating  
❌ DON'T share copyrighted content  
❌ DON'T violate academic integrity  

## 🎓 Educational Use

Perfect for:
- University students
- High school students
- Professional certification prep
- Self-learners
- Study groups

## 🛠️ Customization

Easy to customize:
- Change colors (Tailwind config)
- Modify prompts (prompts.py)
- Add features (new routes/pages)
- Adjust pricing (Stripe dashboard)
- Brand with your logo

## 📝 Next Steps

1. ✅ Follow [SETUP.md](SETUP.md) for detailed instructions
2. ✅ Test all features locally
3. ✅ Review [ARCHITECTURE.md](ARCHITECTURE.md) to understand the system
4. ✅ Customize branding and colors
5. ✅ Follow [DEPLOYMENT.md](DEPLOYMENT.md) to go live
6. ✅ Set up monitoring and backups
7. ✅ Launch and get users!

## 🎉 You're All Set!

You now have a complete, production-ready AI-powered exam prep platform!

**Time to deploy**: 1-2 hours  
**Time to customize**: 2-4 hours  
**Time to launch**: Same day!  

---

**Built with ❤️ for students**

Questions? Review the documentation or check the code comments - everything is thoroughly documented!

**Good luck with your launch! 🚀**
