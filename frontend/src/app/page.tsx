'use client'

import { useState } from 'react'
import ChatInterface from '@/components/ChatInterface'
import DocumentUploader from '@/components/DocumentUploader'
import Header from '@/components/Header'

export default function Home() {
  const [activeTab, setActiveTab] = useState<'chat' | 'upload'>('chat')

  return (
    <main className="flex min-h-screen flex-col bg-slate-50 dark:bg-slate-900">
      <Header />
      
      <div className="container mx-auto px-4 py-8 flex-1 flex flex-col">
        {/* Tab Navigation */}
        <div className="flex space-x-4 mb-6 border-b border-slate-200 dark:border-slate-700">
          <button
            onClick={() => setActiveTab('chat')}
            className={`px-6 py-3 font-medium transition-colors ${
              activeTab === 'chat'
                ? 'border-b-2 border-primary-500 text-primary-600 dark:text-primary-400'
                : 'text-slate-600 dark:text-slate-400 hover:text-slate-900 dark:hover:text-slate-200'
            }`}
          >
            💬 Chat
          </button>
          <button
            onClick={() => setActiveTab('upload')}
            className={`px-6 py-3 font-medium transition-colors ${
              activeTab === 'upload'
                ? 'border-b-2 border-primary-500 text-primary-600 dark:text-primary-400'
                : 'text-slate-600 dark:text-slate-400 hover:text-slate-900 dark:hover:text-slate-200'
            }`}
          >
            📚 Knowledge Base
          </button>
        </div>

        {/* Content */}
        <div className="flex-1">
          {activeTab === 'chat' ? (
            <ChatInterface />
          ) : (
            <DocumentUploader />
          )}
        </div>
      </div>
    </main>
  )
}
