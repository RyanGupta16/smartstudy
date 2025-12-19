-- ============================================
-- SmartExamPrep Database Schema
-- ============================================
-- Run this SQL in your Supabase SQL Editor
-- This creates all tables, RLS policies, and indexes

-- Enable necessary extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- ============================================
-- ENUMS
-- ============================================

CREATE TYPE subscription_tier AS ENUM ('free', 'pro');
CREATE TYPE subscription_status AS ENUM ('active', 'canceled', 'past_due', 'trialing');
CREATE TYPE processing_status AS ENUM ('pending', 'processing', 'completed', 'failed');
CREATE TYPE question_type AS ENUM ('short_answer', 'long_answer', 'numerical', 'mcq');
CREATE TYPE priority_level AS ENUM ('low', 'medium', 'high', 'critical');

-- ============================================
-- TABLES
-- ============================================

-- User Profiles (extends Supabase auth.users)
CREATE TABLE public.profiles (
    id UUID REFERENCES auth.users(id) ON DELETE CASCADE PRIMARY KEY,
    email TEXT UNIQUE NOT NULL,
    full_name TEXT,
    avatar_url TEXT,
    subscription_tier subscription_tier DEFAULT 'free',
    subscription_status subscription_status DEFAULT 'active',
    stripe_customer_id TEXT UNIQUE,
    weekly_uploads_count INTEGER DEFAULT 0,
    weekly_uploads_reset_at TIMESTAMPTZ DEFAULT NOW(),
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Documents (uploaded PDFs)
CREATE TABLE public.documents (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES public.profiles(id) ON DELETE CASCADE NOT NULL,
    title TEXT NOT NULL,
    description TEXT,
    file_path TEXT NOT NULL, -- Supabase Storage path
    file_size_bytes BIGINT NOT NULL,
    file_url TEXT, -- Signed URL (temporary)
    mime_type TEXT DEFAULT 'application/pdf',
    total_pages INTEGER,
    processing_status processing_status DEFAULT 'pending',
    processing_error TEXT,
    processed_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Chapters (extracted from documents)
CREATE TABLE public.chapters (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    document_id UUID REFERENCES public.documents(id) ON DELETE CASCADE NOT NULL,
    user_id UUID REFERENCES public.profiles(id) ON DELETE CASCADE NOT NULL,
    chapter_number INTEGER NOT NULL,
    title TEXT NOT NULL,
    raw_text TEXT NOT NULL,
    cleaned_text TEXT,
    page_start INTEGER,
    page_end INTEGER,
    word_count INTEGER,
    embedding_generated BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Generated Notes
CREATE TABLE public.notes (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    chapter_id UUID REFERENCES public.chapters(id) ON DELETE CASCADE NOT NULL,
    user_id UUID REFERENCES public.profiles(id) ON DELETE CASCADE NOT NULL,
    content TEXT NOT NULL, -- Markdown formatted notes
    summary TEXT,
    key_concepts JSONB, -- Array of key concepts
    exam_tips JSONB, -- Array of exam-specific tips
    formulas JSONB, -- Array of important formulas
    priority_topics JSONB, -- Topics with priority labels
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Questions Bank
CREATE TABLE public.questions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    chapter_id UUID REFERENCES public.chapters(id) ON DELETE CASCADE NOT NULL,
    user_id UUID REFERENCES public.profiles(id) ON DELETE CASCADE NOT NULL,
    question_type question_type NOT NULL,
    question_text TEXT NOT NULL,
    marks INTEGER NOT NULL, -- 2, 5, 10 marks
    answer TEXT, -- Model answer
    hints JSONB, -- Array of hints
    explanation TEXT,
    priority priority_level DEFAULT 'medium',
    difficulty_level INTEGER CHECK (difficulty_level BETWEEN 1 AND 5),
    source_section TEXT, -- Reference to chapter section
    exam_likelihood INTEGER CHECK (exam_likelihood BETWEEN 1 AND 10), -- 1-10 scale
    tags JSONB, -- Array of topic tags
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- MCQ Options (for MCQ questions)
CREATE TABLE public.mcq_options (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    question_id UUID REFERENCES public.questions(id) ON DELETE CASCADE NOT NULL,
    option_text TEXT NOT NULL,
    is_correct BOOLEAN DEFAULT FALSE,
    explanation TEXT, -- Why this option is correct/incorrect
    option_order INTEGER NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Quizzes
CREATE TABLE public.quizzes (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    chapter_id UUID REFERENCES public.chapters(id) ON DELETE CASCADE NOT NULL,
    user_id UUID REFERENCES public.profiles(id) ON DELETE CASCADE NOT NULL,
    title TEXT NOT NULL,
    description TEXT,
    total_questions INTEGER DEFAULT 0,
    time_limit_minutes INTEGER DEFAULT 30,
    passing_score_percentage INTEGER DEFAULT 70,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Quiz Questions (junction table)
CREATE TABLE public.quiz_questions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    quiz_id UUID REFERENCES public.quizzes(id) ON DELETE CASCADE NOT NULL,
    question_id UUID REFERENCES public.questions(id) ON DELETE CASCADE NOT NULL,
    order_index INTEGER NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    UNIQUE(quiz_id, question_id)
);

-- Quiz Attempts
CREATE TABLE public.quiz_attempts (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    quiz_id UUID REFERENCES public.quizzes(id) ON DELETE CASCADE NOT NULL,
    user_id UUID REFERENCES public.profiles(id) ON DELETE CASCADE NOT NULL,
    score NUMERIC(5,2),
    total_questions INTEGER NOT NULL,
    correct_answers INTEGER DEFAULT 0,
    time_taken_seconds INTEGER,
    completed_at TIMESTAMPTZ,
    answers JSONB, -- Array of {question_id, selected_option_id, is_correct}
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Flashcards
CREATE TABLE public.flashcards (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    chapter_id UUID REFERENCES public.chapters(id) ON DELETE CASCADE NOT NULL,
    user_id UUID REFERENCES public.profiles(id) ON DELETE CASCADE NOT NULL,
    front_text TEXT NOT NULL, -- Question/Term
    back_text TEXT NOT NULL, -- Answer/Definition
    hint TEXT,
    priority priority_level DEFAULT 'medium',
    tags JSONB,
    review_count INTEGER DEFAULT 0,
    last_reviewed_at TIMESTAMPTZ,
    next_review_at TIMESTAMPTZ,
    mastery_level INTEGER DEFAULT 0 CHECK (mastery_level BETWEEN 0 AND 5),
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Revision Plans
CREATE TABLE public.revision_plans (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES public.profiles(id) ON DELETE CASCADE NOT NULL,
    title TEXT NOT NULL,
    exam_date DATE NOT NULL,
    total_chapters INTEGER DEFAULT 0,
    completed_chapters INTEGER DEFAULT 0,
    daily_goal_hours NUMERIC(4,2) DEFAULT 2.0,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Revision Schedule Items
CREATE TABLE public.revision_schedule (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    revision_plan_id UUID REFERENCES public.revision_plans(id) ON DELETE CASCADE NOT NULL,
    chapter_id UUID REFERENCES public.chapters(id) ON DELETE CASCADE NOT NULL,
    user_id UUID REFERENCES public.profiles(id) ON DELETE CASCADE NOT NULL,
    scheduled_date DATE NOT NULL,
    estimated_hours NUMERIC(4,2) DEFAULT 1.0,
    completed BOOLEAN DEFAULT FALSE,
    completed_at TIMESTAMPTZ,
    notes TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Study Sessions (for tracking)
CREATE TABLE public.study_sessions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES public.profiles(id) ON DELETE CASCADE NOT NULL,
    chapter_id UUID REFERENCES public.chapters(id) ON DELETE SET NULL,
    session_type TEXT, -- 'notes', 'questions', 'quiz', 'flashcards'
    duration_seconds INTEGER,
    items_reviewed INTEGER DEFAULT 0,
    started_at TIMESTAMPTZ DEFAULT NOW(),
    ended_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Subscriptions (Stripe sync)
CREATE TABLE public.subscriptions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES public.profiles(id) ON DELETE CASCADE NOT NULL,
    stripe_subscription_id TEXT UNIQUE NOT NULL,
    stripe_price_id TEXT NOT NULL,
    status subscription_status NOT NULL,
    current_period_start TIMESTAMPTZ NOT NULL,
    current_period_end TIMESTAMPTZ NOT NULL,
    cancel_at_period_end BOOLEAN DEFAULT FALSE,
    canceled_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Payment History
CREATE TABLE public.payments (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES public.profiles(id) ON DELETE CASCADE NOT NULL,
    stripe_payment_intent_id TEXT UNIQUE NOT NULL,
    amount_cents INTEGER NOT NULL,
    currency TEXT DEFAULT 'usd',
    status TEXT NOT NULL,
    description TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- ============================================
-- INDEXES (for performance)
-- ============================================

CREATE INDEX idx_documents_user_id ON public.documents(user_id);
CREATE INDEX idx_documents_status ON public.documents(processing_status);
CREATE INDEX idx_chapters_document_id ON public.chapters(document_id);
CREATE INDEX idx_chapters_user_id ON public.chapters(user_id);
CREATE INDEX idx_notes_chapter_id ON public.notes(chapter_id);
CREATE INDEX idx_notes_user_id ON public.notes(user_id);
CREATE INDEX idx_questions_chapter_id ON public.questions(chapter_id);
CREATE INDEX idx_questions_user_id ON public.questions(user_id);
CREATE INDEX idx_questions_type ON public.questions(question_type);
CREATE INDEX idx_questions_priority ON public.questions(priority);
CREATE INDEX idx_flashcards_chapter_id ON public.flashcards(chapter_id);
CREATE INDEX idx_flashcards_user_id ON public.flashcards(user_id);
CREATE INDEX idx_flashcards_next_review ON public.flashcards(next_review_at);
CREATE INDEX idx_revision_schedule_date ON public.revision_schedule(scheduled_date);
CREATE INDEX idx_revision_schedule_user_id ON public.revision_schedule(user_id);
CREATE INDEX idx_quiz_attempts_user_id ON public.quiz_attempts(user_id);
CREATE INDEX idx_study_sessions_user_id ON public.study_sessions(user_id);

-- ============================================
-- ROW LEVEL SECURITY (RLS) POLICIES
-- ============================================

-- Enable RLS on all tables
ALTER TABLE public.profiles ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.documents ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.chapters ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.notes ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.questions ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.mcq_options ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.quizzes ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.quiz_questions ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.quiz_attempts ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.flashcards ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.revision_plans ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.revision_schedule ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.study_sessions ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.subscriptions ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.payments ENABLE ROW LEVEL SECURITY;

-- Profiles: Users can read and update their own profile
CREATE POLICY "Users can view own profile" 
    ON public.profiles FOR SELECT 
    USING (auth.uid() = id);

CREATE POLICY "Users can update own profile" 
    ON public.profiles FOR UPDATE 
    USING (auth.uid() = id);

CREATE POLICY "Users can insert own profile" 
    ON public.profiles FOR INSERT 
    WITH CHECK (auth.uid() = id);

-- Documents: Users can only access their own documents
CREATE POLICY "Users can view own documents" 
    ON public.documents FOR SELECT 
    USING (auth.uid() = user_id);

CREATE POLICY "Users can insert own documents" 
    ON public.documents FOR INSERT 
    WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can update own documents" 
    ON public.documents FOR UPDATE 
    USING (auth.uid() = user_id);

CREATE POLICY "Users can delete own documents" 
    ON public.documents FOR DELETE 
    USING (auth.uid() = user_id);

-- Chapters: Users can only access chapters from their documents
CREATE POLICY "Users can view own chapters" 
    ON public.chapters FOR SELECT 
    USING (auth.uid() = user_id);

CREATE POLICY "Users can insert own chapters" 
    ON public.chapters FOR INSERT 
    WITH CHECK (auth.uid() = user_id);

-- Notes: Users can only access their own notes
CREATE POLICY "Users can view own notes" 
    ON public.notes FOR SELECT 
    USING (auth.uid() = user_id);

CREATE POLICY "Users can insert own notes" 
    ON public.notes FOR INSERT 
    WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can update own notes" 
    ON public.notes FOR UPDATE 
    USING (auth.uid() = user_id);

-- Questions: Users can only access their own questions
CREATE POLICY "Users can view own questions" 
    ON public.questions FOR SELECT 
    USING (auth.uid() = user_id);

CREATE POLICY "Users can insert own questions" 
    ON public.questions FOR INSERT 
    WITH CHECK (auth.uid() = user_id);

-- MCQ Options: Users can access options for their questions
CREATE POLICY "Users can view mcq options" 
    ON public.mcq_options FOR SELECT 
    USING (
        EXISTS (
            SELECT 1 FROM public.questions 
            WHERE questions.id = mcq_options.question_id 
            AND questions.user_id = auth.uid()
        )
    );

CREATE POLICY "Users can insert mcq options" 
    ON public.mcq_options FOR INSERT 
    WITH CHECK (
        EXISTS (
            SELECT 1 FROM public.questions 
            WHERE questions.id = mcq_options.question_id 
            AND questions.user_id = auth.uid()
        )
    );

-- Quizzes: Users can only access their own quizzes
CREATE POLICY "Users can view own quizzes" 
    ON public.quizzes FOR SELECT 
    USING (auth.uid() = user_id);

CREATE POLICY "Users can insert own quizzes" 
    ON public.quizzes FOR INSERT 
    WITH CHECK (auth.uid() = user_id);

-- Quiz Questions: Users can access questions in their quizzes
CREATE POLICY "Users can view own quiz questions" 
    ON public.quiz_questions FOR SELECT 
    USING (
        EXISTS (
            SELECT 1 FROM public.quizzes 
            WHERE quizzes.id = quiz_questions.quiz_id 
            AND quizzes.user_id = auth.uid()
        )
    );

CREATE POLICY "Users can insert own quiz questions" 
    ON public.quiz_questions FOR INSERT 
    WITH CHECK (
        EXISTS (
            SELECT 1 FROM public.quizzes 
            WHERE quizzes.id = quiz_questions.quiz_id 
            AND quizzes.user_id = auth.uid()
        )
    );

-- Quiz Attempts: Users can only access their own attempts
CREATE POLICY "Users can view own quiz attempts" 
    ON public.quiz_attempts FOR SELECT 
    USING (auth.uid() = user_id);

CREATE POLICY "Users can insert own quiz attempts" 
    ON public.quiz_attempts FOR INSERT 
    WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can update own quiz attempts" 
    ON public.quiz_attempts FOR UPDATE 
    USING (auth.uid() = user_id);

-- Flashcards: Users can only access their own flashcards
CREATE POLICY "Users can view own flashcards" 
    ON public.flashcards FOR SELECT 
    USING (auth.uid() = user_id);

CREATE POLICY "Users can insert own flashcards" 
    ON public.flashcards FOR INSERT 
    WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can update own flashcards" 
    ON public.flashcards FOR UPDATE 
    USING (auth.uid() = user_id);

CREATE POLICY "Users can delete own flashcards" 
    ON public.flashcards FOR DELETE 
    USING (auth.uid() = user_id);

-- Revision Plans: Users can only access their own plans
CREATE POLICY "Users can view own revision plans" 
    ON public.revision_plans FOR SELECT 
    USING (auth.uid() = user_id);

CREATE POLICY "Users can insert own revision plans" 
    ON public.revision_plans FOR INSERT 
    WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can update own revision plans" 
    ON public.revision_plans FOR UPDATE 
    USING (auth.uid() = user_id);

CREATE POLICY "Users can delete own revision plans" 
    ON public.revision_plans FOR DELETE 
    USING (auth.uid() = user_id);

-- Revision Schedule: Users can only access their own schedule
CREATE POLICY "Users can view own revision schedule" 
    ON public.revision_schedule FOR SELECT 
    USING (auth.uid() = user_id);

CREATE POLICY "Users can insert own revision schedule" 
    ON public.revision_schedule FOR INSERT 
    WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can update own revision schedule" 
    ON public.revision_schedule FOR UPDATE 
    USING (auth.uid() = user_id);

-- Study Sessions: Users can only access their own sessions
CREATE POLICY "Users can view own study sessions" 
    ON public.study_sessions FOR SELECT 
    USING (auth.uid() = user_id);

CREATE POLICY "Users can insert own study sessions" 
    ON public.study_sessions FOR INSERT 
    WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can update own study sessions" 
    ON public.study_sessions FOR UPDATE 
    USING (auth.uid() = user_id);

-- Subscriptions: Users can only access their own subscriptions
CREATE POLICY "Users can view own subscriptions" 
    ON public.subscriptions FOR SELECT 
    USING (auth.uid() = user_id);

CREATE POLICY "Users can insert own subscriptions" 
    ON public.subscriptions FOR INSERT 
    WITH CHECK (auth.uid() = user_id);

-- Payments: Users can only access their own payment history
CREATE POLICY "Users can view own payments" 
    ON public.payments FOR SELECT 
    USING (auth.uid() = user_id);

-- ============================================
-- FUNCTIONS AND TRIGGERS
-- ============================================

-- Function to update updated_at timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- Apply updated_at trigger to relevant tables
CREATE TRIGGER update_profiles_updated_at BEFORE UPDATE ON public.profiles
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_documents_updated_at BEFORE UPDATE ON public.documents
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_notes_updated_at BEFORE UPDATE ON public.notes
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_flashcards_updated_at BEFORE UPDATE ON public.flashcards
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_revision_plans_updated_at BEFORE UPDATE ON public.revision_plans
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_revision_schedule_updated_at BEFORE UPDATE ON public.revision_schedule
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_subscriptions_updated_at BEFORE UPDATE ON public.subscriptions
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- Function to create profile on user signup
CREATE OR REPLACE FUNCTION public.handle_new_user()
RETURNS TRIGGER AS $$
BEGIN
    INSERT INTO public.profiles (id, email, full_name)
    VALUES (
        NEW.id,
        NEW.email,
        COALESCE(NEW.raw_user_meta_data->>'full_name', '')
    );
    RETURN NEW;
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

-- Trigger to create profile automatically
CREATE TRIGGER on_auth_user_created
    AFTER INSERT ON auth.users
    FOR EACH ROW EXECUTE FUNCTION public.handle_new_user();

-- Function to reset weekly upload count
CREATE OR REPLACE FUNCTION reset_weekly_uploads()
RETURNS void AS $$
BEGIN
    UPDATE public.profiles
    SET 
        weekly_uploads_count = 0,
        weekly_uploads_reset_at = NOW()
    WHERE weekly_uploads_reset_at < NOW() - INTERVAL '7 days';
END;
$$ LANGUAGE plpgsql;

-- ============================================
-- STORAGE BUCKET SETUP
-- ============================================
-- Run these commands in Supabase Dashboard > Storage

-- Create a storage bucket for PDFs (run via Supabase UI or API)
-- Bucket name: 'documents'
-- Public: false (private bucket with signed URLs)

-- Storage policy (add via Supabase UI):
-- Policy name: Users can upload their own documents
-- Allowed operations: INSERT
-- Policy definition:
-- (bucket_id = 'documents' AND auth.uid()::text = (storage.foldername(name))[1])

-- Policy name: Users can read their own documents
-- Allowed operations: SELECT
-- Policy definition:
-- (bucket_id = 'documents' AND auth.uid()::text = (storage.foldername(name))[1])

-- Policy name: Users can delete their own documents
-- Allowed operations: DELETE
-- Policy definition:
-- (bucket_id = 'documents' AND auth.uid()::text = (storage.foldername(name))[1])

-- ============================================
-- INITIAL DATA / SEED (Optional)
-- ============================================

-- You can add sample subscription tiers or other initial data here

COMMENT ON TABLE public.profiles IS 'User profiles extending Supabase auth';
COMMENT ON TABLE public.documents IS 'Uploaded PDF documents';
COMMENT ON TABLE public.chapters IS 'Extracted chapters from documents';
COMMENT ON TABLE public.notes IS 'AI-generated exam-focused notes';
COMMENT ON TABLE public.questions IS 'Practice questions bank';
COMMENT ON TABLE public.flashcards IS 'Spaced repetition flashcards';
COMMENT ON TABLE public.revision_plans IS 'Personalized revision schedules';

-- ============================================
-- COMPLETE
-- ============================================
-- Schema setup complete!
-- Next steps:
-- 1. Create storage bucket 'documents' in Supabase dashboard
-- 2. Set up storage policies as described above
-- 3. Configure authentication providers
-- 4. Set up Stripe webhooks
