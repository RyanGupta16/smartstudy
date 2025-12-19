/**
 * Supabase Client Configuration
 * Provides authenticated Supabase client for frontend
 */

import { createClient } from '@supabase/supabase-js'

// Hardcoded for development - replace with env vars in production
const supabaseUrl = 'https://erdcnrlirfgwiflxreit.supabase.co'
const supabaseAnonKey = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImVyZGNucmxpcmZnd2lmbHhyZWl0Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjU5MDk4OTUsImV4cCI6MjA4MTQ4NTg5NX0.jBuJHH02JDmpPO0glqnYCI9SzIL-bDyksBt-REEXIYY'

export const supabase = createClient(supabaseUrl, supabaseAnonKey)

/**
 * Sign up a new user
 */
export async function signUp(email, password, fullName) {
  const { data, error } = await supabase.auth.signUp({
    email,
    password,
    options: {
      data: {
        full_name: fullName,
      },
    },
  })
  
  return { data, error }
}

/**
 * Sign in existing user
 */
export async function signIn(email, password) {
  const { data, error } = await supabase.auth.signInWithPassword({
    email,
    password,
  })
  
  return { data, error }
}

/**
 * Sign out current user
 */
export async function signOut() {
  const { error } = await supabase.auth.signOut()
  return { error }
}

/**
 * Get current user session
 */
export async function getSession() {
  const { data: { session }, error } = await supabase.auth.getSession()
  return { session, error }
}

/**
 * Get current user
 */
export async function getUser() {
  const { data: { user }, error } = await supabase.auth.getUser()
  return { user, error }
}

/**
 * Get user profile
 */
export async function getUserProfile(userId) {
  const { data, error } = await supabase
    .from('profiles')
    .select('*')
    .eq('id', userId)
    .single()
  
  return { data, error }
}

/**
 * Update user profile
 */
export async function updateUserProfile(userId, updates) {
  const { data, error } = await supabase
    .from('profiles')
    .update(updates)
    .eq('id', userId)
    .select()
    .single()
  
  return { data, error }
}

/**
 * Upload file to Supabase Storage
 */
export async function uploadFile(bucket, path, file) {
  const { data, error } = await supabase.storage
    .from(bucket)
    .upload(path, file)
  
  return { data, error }
}

/**
 * Get signed URL for private file
 */
export async function getSignedUrl(bucket, path, expiresIn = 3600) {
  const { data, error } = await supabase.storage
    .from(bucket)
    .createSignedUrl(path, expiresIn)
  
  return { data, error }
}

/**
 * Delete file from storage
 */
export async function deleteFile(bucket, path) {
  const { data, error } = await supabase.storage
    .from(bucket)
    .remove([path])
  
  return { data, error }
}
