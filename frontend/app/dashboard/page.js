'use client'

import { useEffect, useState } from 'react'
import { useRouter } from 'next/navigation'
import Link from 'next/link'
import { getUser, getUserProfile, signOut } from '@/lib/supabase'
import { getDocuments, getTodaySchedule, getFlashcardStats } from '@/lib/api'
import { 
  FiBookOpen, FiUpload, FiFileText, FiCheckCircle, 
  FiClock, FiTrendingUp, FiLogOut, FiSettings,
  FiBook, FiHelpCircle, FiCreditCard
} from 'react-icons/fi'

export default function DashboardPage() {
  const router = useRouter()
  const [user, setUser] = useState(null)
  const [profile, setProfile] = useState(null)
  const [documents, setDocuments] = useState([])
  const [todaySchedule, setTodaySchedule] = useState([])
  const [flashcardStats, setFlashcardStats] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadData()
  }, [])

  const loadData = async () => {
    // Get user
    const { user: currentUser } = await getUser()
    if (!currentUser) {
      router.push('/auth/login')
      return
    }
    setUser(currentUser)

    // Get profile
    const { data: profileData } = await getUserProfile(currentUser.id)
    setProfile(profileData)

    // Get documents
    const { data: docsData } = await getDocuments(currentUser.id)
    if (docsData) setDocuments(docsData.documents || [])

    // Get today's schedule
    const { data: scheduleData } = await getTodaySchedule(currentUser.id)
    if (scheduleData) setTodaySchedule(scheduleData.schedule || [])

    // Get flashcard stats
    const { data: statsData } = await getFlashcardStats(currentUser.id)
    if (statsData) setFlashcardStats(statsData.stats)

    setLoading(false)
  }

  const handleSignOut = async () => {
    await signOut()
    router.push('/')
  }

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto mb-4"></div>
          <p className="text-gray-600">Loading your dashboard...</p>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Navigation */}
      <nav className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center">
              <FiBookOpen className="text-primary-600 text-3xl mr-2" />
              <span className="text-2xl font-bold text-gray-900">SmartExamPrep</span>
            </div>
            <div className="flex items-center space-x-4">
              <span className="text-sm text-gray-600">
                {profile?.subscription_tier === 'pro' ? (
                  <span className="bg-primary-100 text-primary-800 px-3 py-1 rounded-full font-medium">
                    Pro
                  </span>
                ) : (
                  <span className="bg-gray-200 text-gray-700 px-3 py-1 rounded-full">
                    Free
                  </span>
                )}
              </span>
              <Link href="/settings" className="text-gray-600 hover:text-gray-900">
                <FiSettings className="text-xl" />
              </Link>
              <button onClick={handleSignOut} className="text-gray-600 hover:text-gray-900">
                <FiLogOut className="text-xl" />
              </button>
            </div>
          </div>
        </div>
      </nav>

      {/* Main Content */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Welcome Section */}
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900">
            Welcome back, {profile?.full_name || user?.email}!
          </h1>
          <p className="text-gray-600 mt-1">Here's your study progress for today</p>
        </div>

        {/* Stats Grid */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
          <div className="card bg-primary-50 border-primary-200">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm text-primary-600 font-medium">Documents</p>
                <p className="text-3xl font-bold text-primary-900">{documents.length}</p>
              </div>
              <FiFileText className="text-4xl text-primary-600" />
            </div>
          </div>

          <div className="card bg-green-50 border-green-200">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm text-green-600 font-medium">Completed Today</p>
                <p className="text-3xl font-bold text-green-900">
                  {todaySchedule.filter(s => s.completed).length}
                </p>
              </div>
              <FiCheckCircle className="text-4xl text-green-600" />
            </div>
          </div>

          <div className="card bg-orange-50 border-orange-200">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm text-orange-600 font-medium">Due Flashcards</p>
                <p className="text-3xl font-bold text-orange-900">
                  {flashcardStats?.due_for_review || 0}
                </p>
              </div>
              <FiClock className="text-4xl text-orange-600" />
            </div>
          </div>

          <div className="card bg-purple-50 border-purple-200">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm text-purple-600 font-medium">Mastery</p>
                <p className="text-3xl font-bold text-purple-900">
                  {flashcardStats?.mastery_percentage?.toFixed(0) || 0}%
                </p>
              </div>
              <FiTrendingUp className="text-4xl text-purple-600" />
            </div>
          </div>
        </div>

        {/* Quick Actions */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          <Link href="/upload" className="card hover:shadow-lg transition-shadow cursor-pointer bg-gradient-to-br from-primary-500 to-primary-600 text-white">
            <FiUpload className="text-4xl mb-4" />
            <h3 className="text-xl font-semibold mb-2">Upload Document</h3>
            <p className="text-primary-100">Upload a new PDF to start studying</p>
          </Link>

          <Link href="/flashcards" className="card hover:shadow-lg transition-shadow cursor-pointer">
            <FiBook className="text-4xl text-primary-600 mb-4" />
            <h3 className="text-xl font-semibold mb-2">Review Flashcards</h3>
            <p className="text-gray-600">Practice with spaced repetition</p>
          </Link>

          <Link href="/revision" className="card hover:shadow-lg transition-shadow cursor-pointer">
            <FiClock className="text-4xl text-primary-600 mb-4" />
            <h3 className="text-xl font-semibold mb-2">Revision Planner</h3>
            <p className="text-gray-600">Create your study schedule</p>
          </Link>
        </div>

        {/* Recent Documents */}
        <div className="card mb-8">
          <div className="flex justify-between items-center mb-6">
            <h2 className="text-2xl font-bold">Recent Documents</h2>
            <Link href="/documents" className="text-primary-600 hover:text-primary-700 text-sm font-medium">
              View All
            </Link>
          </div>
          
          {documents.length === 0 ? (
            <div className="text-center py-12">
              <FiFileText className="text-6xl text-gray-300 mx-auto mb-4" />
              <p className="text-gray-600 mb-4">No documents yet</p>
              <Link href="/upload" className="btn btn-primary">
                Upload Your First Document
              </Link>
            </div>
          ) : (
            <div className="space-y-4">
              {documents.slice(0, 5).map(doc => (
                <Link 
                  key={doc.id} 
                  href={`/documents/${doc.id}`}
                  className="flex items-center justify-between p-4 border border-gray-200 rounded-lg hover:border-primary-300 hover:bg-primary-50 transition-colors"
                >
                  <div className="flex items-center space-x-4">
                    <FiFileText className="text-2xl text-gray-400" />
                    <div>
                      <h3 className="font-medium">{doc.title}</h3>
                      <p className="text-sm text-gray-600">
                        {doc.processing_status === 'completed' ? (
                          <span className="text-green-600">✓ Ready</span>
                        ) : doc.processing_status === 'processing' ? (
                          <span className="text-orange-600">⟳ Processing...</span>
                        ) : doc.processing_status === 'failed' ? (
                          <span className="text-red-600">✗ Failed</span>
                        ) : (
                          <span className="text-gray-600">⋯ Pending</span>
                        )}
                        {' • '}
                        {new Date(doc.created_at).toLocaleDateString()}
                      </p>
                    </div>
                  </div>
                  <div className="text-primary-600">→</div>
                </Link>
              ))}
            </div>
          )}
        </div>

        {/* Today's Schedule */}
        {todaySchedule.length > 0 && (
          <div className="card">
            <h2 className="text-2xl font-bold mb-6">Today's Schedule</h2>
            <div className="space-y-3">
              {todaySchedule.map(item => (
                <div 
                  key={item.id}
                  className={`p-4 border rounded-lg ${
                    item.completed ? 'bg-green-50 border-green-200' : 'border-gray-200'
                  }`}
                >
                  <div className="flex items-center justify-between">
                    <div className="flex items-center space-x-3">
                      {item.completed ? (
                        <FiCheckCircle className="text-green-600 text-xl" />
                      ) : (
                        <div className="w-5 h-5 border-2 border-gray-300 rounded-full"></div>
                      )}
                      <div>
                        <h4 className="font-medium">
                          Chapter {item.chapters?.chapter_number}: {item.chapters?.title}
                        </h4>
                        <p className="text-sm text-gray-600">
                          {item.estimated_hours} hours • {item.completed ? 'Completed' : 'Pending'}
                        </p>
                      </div>
                    </div>
                    {!item.completed && (
                      <Link
                        href={`/chapters/${item.chapter_id}`}
                        className="btn btn-primary btn-sm"
                      >
                        Start
                      </Link>
                    )}
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  )
}
