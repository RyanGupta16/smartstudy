/**
 * Landing Page
 * Main entry point for unauthenticated users
 */

import Link from 'next/link'
import { FiBookOpen, FiCheckCircle, FiClock, FiZap, FiTarget, FiTrendingUp } from 'react-icons/fi'

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-primary-50 via-white to-primary-50">
      {/* Navigation */}
      <nav className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center">
              <FiBookOpen className="text-primary-600 text-3xl mr-2" />
              <span className="text-2xl font-bold text-gray-900">SmartExamPrep</span>
            </div>
            <div className="flex space-x-4">
              <Link href="/auth/login" className="btn btn-secondary">
                Login
              </Link>
              <Link href="/auth/signup" className="btn btn-primary">
                Get Started
              </Link>
            </div>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20">
        <div className="text-center">
          <h1 className="text-5xl md:text-6xl font-extrabold text-gray-900 mb-6">
            Ace Your Exams with
            <span className="text-primary-600"> AI-Powered</span> Preparation
          </h1>
          <p className="text-xl text-gray-600 mb-8 max-w-3xl mx-auto">
            Transform your study materials into structured notes, practice questions, 
            quizzes, and flashcards. Let AI help you prepare smarter, not harder.
          </p>
          <div className="flex justify-center space-x-4">
            <Link href="/auth/signup" className="btn btn-primary text-lg px-8 py-3">
              Start Free Trial
            </Link>
            <Link href="#features" className="btn btn-secondary text-lg px-8 py-3">
              Learn More
            </Link>
          </div>
        </div>

        {/* Stats */}
        <div className="mt-20 grid grid-cols-1 md:grid-cols-3 gap-8">
          <div className="text-center">
            <div className="text-4xl font-bold text-primary-600">10,000+</div>
            <div className="text-gray-600 mt-2">Students Helped</div>
          </div>
          <div className="text-center">
            <div className="text-4xl font-bold text-primary-600">50,000+</div>
            <div className="text-gray-600 mt-2">Questions Generated</div>
          </div>
          <div className="text-center">
            <div className="text-4xl font-bold text-primary-600">95%</div>
            <div className="text-gray-600 mt-2">Success Rate</div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section id="features" className="bg-white py-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <h2 className="text-4xl font-bold text-center text-gray-900 mb-12">
            Everything You Need to Succeed
          </h2>
          
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            {features.map((feature, idx) => (
              <div key={idx} className="card hover:shadow-lg transition-shadow">
                <div className="text-primary-600 text-4xl mb-4">{feature.icon}</div>
                <h3 className="text-xl font-semibold mb-2">{feature.title}</h3>
                <p className="text-gray-600">{feature.description}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* How It Works */}
      <section className="py-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <h2 className="text-4xl font-bold text-center text-gray-900 mb-12">
            How It Works
          </h2>
          
          <div className="space-y-8">
            {steps.map((step, idx) => (
              <div key={idx} className="flex items-start space-x-6">
                <div className="flex-shrink-0 w-12 h-12 bg-primary-600 text-white rounded-full flex items-center justify-center text-xl font-bold">
                  {idx + 1}
                </div>
                <div>
                  <h3 className="text-2xl font-semibold mb-2">{step.title}</h3>
                  <p className="text-gray-600 text-lg">{step.description}</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Pricing */}
      <section className="bg-white py-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <h2 className="text-4xl font-bold text-center text-gray-900 mb-12">
            Simple, Transparent Pricing
          </h2>
          
          <div className="grid grid-cols-1 md:grid-cols-2 gap-8 max-w-4xl mx-auto">
            {/* Free Tier */}
            <div className="card border-2 border-gray-200">
              <h3 className="text-2xl font-bold mb-4">Free</h3>
              <div className="text-4xl font-bold mb-6">$0<span className="text-lg text-gray-600">/month</span></div>
              <ul className="space-y-3 mb-8">
                <li className="flex items-center">
                  <FiCheckCircle className="text-green-500 mr-2" />
                  <span>3 PDF uploads per week</span>
                </li>
                <li className="flex items-center">
                  <FiCheckCircle className="text-green-500 mr-2" />
                  <span>Basic notes generation</span>
                </li>
                <li className="flex items-center">
                  <FiCheckCircle className="text-green-500 mr-2" />
                  <span>10 questions per chapter</span>
                </li>
                <li className="flex items-center">
                  <FiCheckCircle className="text-green-500 mr-2" />
                  <span>Basic flashcards</span>
                </li>
              </ul>
              <Link href="/auth/signup" className="btn btn-secondary w-full">
                Get Started
              </Link>
            </div>

            {/* Pro Tier */}
            <div className="card border-2 border-primary-600 relative">
              <div className="absolute top-0 right-0 bg-primary-600 text-white px-3 py-1 rounded-bl-lg text-sm font-semibold">
                Popular
              </div>
              <h3 className="text-2xl font-bold mb-4">Pro</h3>
              <div className="text-4xl font-bold mb-6">$9.99<span className="text-lg text-gray-600">/month</span></div>
              <ul className="space-y-3 mb-8">
                <li className="flex items-center">
                  <FiCheckCircle className="text-green-500 mr-2" />
                  <span className="font-semibold">Unlimited PDF uploads</span>
                </li>
                <li className="flex items-center">
                  <FiCheckCircle className="text-green-500 mr-2" />
                  <span>Advanced AI analysis</span>
                </li>
                <li className="flex items-center">
                  <FiCheckCircle className="text-green-500 mr-2" />
                  <span>Complete question bank</span>
                </li>
                <li className="flex items-center">
                  <FiCheckCircle className="text-green-500 mr-2" />
                  <span>Revision planner</span>
                </li>
                <li className="flex items-center">
                  <FiCheckCircle className="text-green-500 mr-2" />
                  <span>Priority processing</span>
                </li>
                <li className="flex items-center">
                  <FiCheckCircle className="text-green-500 mr-2" />
                  <span>Advanced analytics</span>
                </li>
              </ul>
              <Link href="/auth/signup" className="btn btn-primary w-full">
                Start Free Trial
              </Link>
            </div>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="bg-primary-600 py-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
          <h2 className="text-4xl font-bold text-white mb-6">
            Ready to Transform Your Study Routine?
          </h2>
          <p className="text-xl text-primary-100 mb-8 max-w-2xl mx-auto">
            Join thousands of students who are already acing their exams with SmartExamPrep
          </p>
          <Link href="/auth/signup" className="btn bg-white text-primary-600 hover:bg-gray-100 text-lg px-8 py-3">
            Get Started Free
          </Link>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-gray-900 text-gray-400 py-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
            <div>
              <div className="flex items-center mb-4">
                <FiBookOpen className="text-primary-400 text-2xl mr-2" />
                <span className="text-white text-xl font-bold">SmartExamPrep</span>
              </div>
              <p className="text-sm">AI-powered exam preparation for students</p>
            </div>
            <div>
              <h4 className="text-white font-semibold mb-4">Product</h4>
              <ul className="space-y-2 text-sm">
                <li><a href="#features" className="hover:text-white">Features</a></li>
                <li><a href="#pricing" className="hover:text-white">Pricing</a></li>
                <li><a href="#" className="hover:text-white">FAQ</a></li>
              </ul>
            </div>
            <div>
              <h4 className="text-white font-semibold mb-4">Company</h4>
              <ul className="space-y-2 text-sm">
                <li><a href="#" className="hover:text-white">About</a></li>
                <li><a href="#" className="hover:text-white">Blog</a></li>
                <li><a href="#" className="hover:text-white">Contact</a></li>
              </ul>
            </div>
            <div>
              <h4 className="text-white font-semibold mb-4">Legal</h4>
              <ul className="space-y-2 text-sm">
                <li><a href="#" className="hover:text-white">Privacy Policy</a></li>
                <li><a href="#" className="hover:text-white">Terms of Service</a></li>
              </ul>
            </div>
          </div>
          <div className="border-t border-gray-800 mt-8 pt-8 text-center text-sm">
            <p>&copy; 2024 SmartExamPrep. All rights reserved. Built for ethical exam preparation.</p>
          </div>
        </div>
      </footer>
    </div>
  )
}

const features = [
  {
    icon: <FiZap />,
    title: "AI-Powered Notes",
    description: "Upload your PDFs and get structured, exam-focused notes instantly"
  },
  {
    icon: <FiTarget />,
    title: "Practice Questions",
    description: "Get 2, 5, and 10-mark questions tailored to your syllabus"
  },
  {
    icon: <FiCheckCircle />,
    title: "MCQ Quizzes",
    description: "Test your knowledge with auto-generated multiple-choice quizzes"
  },
  {
    icon: <FiBookOpen />,
    title: "Smart Flashcards",
    description: "Spaced repetition flashcards that adapt to your learning"
  },
  {
    icon: <FiClock />,
    title: "Revision Planner",
    description: "Personalized study schedule based on your exam date"
  },
  {
    icon: <FiTrendingUp />,
    title: "Progress Tracking",
    description: "Monitor your preparation and identify weak areas"
  }
]

const steps = [
  {
    title: "Upload Your Materials",
    description: "Upload chapter PDFs, notes, or study materials in any format"
  },
  {
    title: "AI Analysis",
    description: "Our AI analyzes your content and identifies key exam topics"
  },
  {
    title: "Get Study Resources",
    description: "Receive structured notes, questions, quizzes, and flashcards"
  },
  {
    title: "Study & Track Progress",
    description: "Follow your personalized revision plan and ace your exams"
  }
]
