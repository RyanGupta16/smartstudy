# 🚀 Complete Deployment Guide

This guide covers deploying SmartExamPrep to production.

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Supabase Setup](#supabase-setup)
3. [Backend Deployment](#backend-deployment)
4. [Frontend Deployment](#frontend-deployment)
5. [Stripe Integration](#stripe-integration)
6. [Domain & DNS](#domain--dns)
7. [Monitoring](#monitoring)

---

## Prerequisites

Before deployment, ensure you have:

- ✅ Supabase account (https://supabase.com)
- ✅ OpenAI API key (https://platform.openai.com)
- ✅ Stripe account (https://stripe.com)
- ✅ GitHub account for code hosting
- ✅ Vercel account for frontend (or alternative)
- ✅ Railway/Render account for backend (or alternative)

---

## Supabase Setup

### Step 1: Create Project

1. Go to https://supabase.com/dashboard
2. Click "New Project"
3. Fill in details:
   - Name: `smartexamprep-prod`
   - Database Password: (Generate strong password)
   - Region: (Choose closest to your users)
4. Wait for project to initialize (~2 minutes)

### Step 2: Run Database Schema

1. In Supabase Dashboard, go to SQL Editor
2. Open the file: `supabase/schema.sql`
3. Copy entire contents
4. Paste into SQL Editor
5. Click "Run"
6. Verify: Check Database > Tables to see all tables created

### Step 3: Setup Storage

1. Go to Storage
2. Create new bucket:
   - Name: `documents`
   - Public: `false` (private bucket)
3. Add Storage Policies:
   ```sql
   -- Allow users to upload to their own folder
   CREATE POLICY "Users can upload documents"
   ON storage.objects FOR INSERT
   WITH CHECK (
     bucket_id = 'documents' 
     AND auth.uid()::text = (storage.foldername(name))[1]
   );
   
   -- Allow users to read their own files
   CREATE POLICY "Users can read own documents"
   ON storage.objects FOR SELECT
   USING (
     bucket_id = 'documents' 
     AND auth.uid()::text = (storage.foldername(name))[1]
   );
   
   -- Allow users to delete their own files
   CREATE POLICY "Users can delete own documents"
   ON storage.objects FOR DELETE
   USING (
     bucket_id = 'documents' 
     AND auth.uid()::text = (storage.foldername(name))[1]
   );
   ```

### Step 4: Configure Auth

1. Go to Authentication > Settings
2. Enable Email Auth
3. Disable email confirmations for testing (enable in production)
4. Configure email templates (optional)
5. Set Site URL: `https://yourdomain.com`
6. Add Redirect URLs:
   - `https://yourdomain.com/auth/callback`
   - `http://localhost:3000/auth/callback` (for development)

### Step 5: Get API Keys

1. Go to Settings > API
2. Copy these values:
   - **Project URL**: `https://xxxxx.supabase.co`
   - **anon public key**: `eyJhbG...` (for frontend)
   - **service_role key**: `eyJhbG...` (for backend - KEEP SECRET!)

---

## Backend Deployment

### Option A: Railway

1. **Create Account**: https://railway.app
2. **New Project**: 
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Connect your repository
   - Select `smart-exam-prep/backend` directory
3. **Environment Variables**:
   ```
   SUPABASE_URL=https://xxxxx.supabase.co
   SUPABASE_SERVICE_KEY=your-service-key
   OPENAI_API_KEY=sk-your-key
   STRIPE_SECRET_KEY=sk_live_your-key
   STRIPE_WEBHOOK_SECRET=whsec_your-key
   ENVIRONMENT=production
   DEBUG=false
   API_HOST=0.0.0.0
   API_PORT=8000
   CORS_ORIGINS=https://yourdomain.com
   ```
4. **Configure Build**:
   - Root Directory: `/backend`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
5. **Deploy**: Railway will auto-deploy
6. **Get URL**: Copy your Railway URL (e.g., `https://smartexamprep-backend.railway.app`)

### Option B: Render

1. **Create Account**: https://render.com
2. **New Web Service**:
   - Connect GitHub repository
   - Select `backend` folder
3. **Settings**:
   - Name: `smartexamprep-backend`
   - Environment: `Python 3`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
4. **Environment Variables**: (Same as Railway above)
5. **Deploy**
6. **Get URL**: Copy your Render URL

### Option C: Docker (Self-Hosted)

```dockerfile
# backend/Dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Deploy with:
```bash
docker build -t smartexamprep-backend .
docker run -p 8000:8000 --env-file .env smartexamprep-backend
```

---

## Frontend Deployment

### Option A: Vercel (Recommended)

1. **Install Vercel CLI**:
   ```bash
   npm install -g vercel
   ```

2. **Navigate to Frontend**:
   ```bash
   cd frontend
   ```

3. **Login to Vercel**:
   ```bash
   vercel login
   ```

4. **Deploy**:
   ```bash
   vercel --prod
   ```

5. **Environment Variables** (in Vercel Dashboard):
   ```
   NEXT_PUBLIC_SUPABASE_URL=https://xxxxx.supabase.co
   NEXT_PUBLIC_SUPABASE_ANON_KEY=your-anon-key
   NEXT_PUBLIC_API_URL=https://your-backend.railway.app
   NEXT_PUBLIC_STRIPE_PUBLIC_KEY=pk_live_your-key
   ```

6. **Domain**: Vercel provides a free domain, or add your custom domain

### Option B: Netlify

1. **Create Account**: https://netlify.com
2. **New Site from Git**:
   - Connect GitHub
   - Select repository
   - Base directory: `frontend`
   - Build command: `npm run build`
   - Publish directory: `.next`
3. **Environment Variables**: (Same as Vercel)
4. **Deploy**

### Option C: Self-Hosted with PM2

```bash
cd frontend
npm run build
npm install -g pm2
pm2 start npm --name "smartexamprep-frontend" -- start
pm2 save
pm2 startup
```

---

## Stripe Integration

### Step 1: Create Products

1. Go to Stripe Dashboard
2. Products > Add Product:
   - **Product 1**: SmartExamPrep Free (for tracking only)
   - **Product 2**: SmartExamPrep Pro
     - Price: $9.99/month
     - Recurring: Monthly
     - Copy Price ID (e.g., `price_xxxxx`)

### Step 2: Setup Webhooks

1. Go to Developers > Webhooks
2. Add Endpoint:
   - URL: `https://your-backend.railway.app/api/webhooks/stripe`
   - Events to send:
     - `customer.subscription.created`
     - `customer.subscription.updated`
     - `customer.subscription.deleted`
     - `invoice.payment_succeeded`
     - `invoice.payment_failed`
3. Copy **Signing Secret**: `whsec_xxxxx`
4. Add to backend environment variables

### Step 3: Test Webhooks

Use Stripe CLI:
```bash
stripe listen --forward-to https://your-backend.railway.app/api/webhooks/stripe
stripe trigger customer.subscription.created
```

---

## Domain & DNS

### Setup Custom Domain

1. **Register Domain** (Namecheap, GoDaddy, etc.)

2. **Frontend DNS** (Vercel):
   - Add domain in Vercel dashboard
   - Update DNS records:
     ```
     Type: A
     Name: @
     Value: 76.76.21.21
     
     Type: CNAME
     Name: www
     Value: cname.vercel-dns.com
     ```

3. **Backend DNS** (Railway/Render):
   - Add custom domain in platform
   - Update DNS:
     ```
     Type: CNAME
     Name: api
     Value: your-backend.railway.app
     ```

4. **SSL**: Both Vercel and Railway auto-provision SSL certificates

---

## Monitoring & Maintenance

### Health Checks

Backend health endpoint:
```
GET https://your-backend.railway.app/health
```

Setup monitoring with:
- **UptimeRobot**: https://uptimerobot.com (free)
- **Pingdom**: https://pingdom.com
- **Better Uptime**: https://betteruptime.com

### Logging

**Backend Logs**:
- Railway: View in dashboard
- Render: View in dashboard
- Self-hosted: Use `pm2 logs`

**Frontend Logs**:
- Vercel: Real-time function logs in dashboard
- Netlify: Function logs in dashboard

### Database Backups

Supabase automatically backs up your database daily.

Manual backup:
1. Go to Database > Backups
2. Click "Backup now"
3. Download backup file

### Monitoring Costs

Monitor your usage:
- **Supabase**: Database size, API requests
- **OpenAI**: Token usage (set billing alerts)
- **Stripe**: Transaction fees
- **Vercel/Railway**: Compute time

---

## Security Checklist

Before going live:

- ✅ Change all default passwords
- ✅ Rotate API keys
- ✅ Enable Supabase RLS on all tables
- ✅ Set up CORS properly
- ✅ Enable rate limiting
- ✅ Use HTTPS everywhere
- ✅ Set up proper error logging
- ✅ Configure CSP headers
- ✅ Enable Stripe webhook signature verification
- ✅ Set up monitoring and alerts
- ✅ Test payment flows in Stripe test mode first
- ✅ Review and test all user flows
- ✅ Set up automated backups

---

## Scaling

As your app grows:

1. **Database**: 
   - Upgrade Supabase tier for more connections
   - Add database indexes for slow queries

2. **Backend**:
   - Scale Railway/Render instances
   - Add Redis for caching
   - Implement queue system (Celery/Bull)

3. **Frontend**:
   - Vercel auto-scales
   - Consider CDN for static assets
   - Implement client-side caching

4. **AI Processing**:
   - Batch API requests
   - Implement request queuing
   - Consider fine-tuning your own models

---

## Troubleshooting

### Common Issues

**Backend won't start**:
- Check environment variables are set correctly
- Verify Supabase connection
- Check logs for import errors

**Frontend can't connect to backend**:
- Verify CORS settings in backend
- Check API_URL environment variable
- Verify backend is running

**File uploads fail**:
- Check Supabase storage bucket exists
- Verify storage policies are correct
- Check file size limits

**Stripe webhooks not working**:
- Verify webhook endpoint URL
- Check signing secret matches
- Test with Stripe CLI

---

## Production Checklist

Before launching:

- ✅ All environment variables set correctly
- ✅ Database schema deployed
- ✅ Storage bucket configured with policies
- ✅ Auth settings configured
- ✅ Stripe products and prices created
- ✅ Webhooks configured and tested
- ✅ Custom domain configured
- ✅ SSL certificates active
- ✅ Error monitoring set up
- ✅ Backups configured
- ✅ Legal pages (Privacy, Terms) added
- ✅ Email templates customized
- ✅ Rate limiting enabled
- ✅ Load testing completed
- ✅ Security audit passed

---

## Support & Updates

For issues:
1. Check logs first
2. Review error messages
3. Test in development environment
4. Check API documentation
5. Review Supabase/Stripe docs

Regular maintenance:
- Update dependencies monthly
- Review security advisories
- Monitor costs and usage
- Backup database weekly
- Test critical flows monthly

---

**Congratulations!** 🎉 Your SmartExamPrep platform is now deployed and ready for users!
