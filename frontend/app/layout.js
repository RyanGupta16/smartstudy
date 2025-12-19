import './globals.css'

export const metadata = {
  title: 'SmartExamPrep - AI-Powered Exam Preparation',
  description: 'Transform your study materials into structured notes, questions, and flashcards with AI',
}

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
