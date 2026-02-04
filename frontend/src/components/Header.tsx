'use client'

import { Bot } from 'lucide-react'

export default function Header() {
  return (
    <header className="bg-white dark:bg-slate-800 shadow-sm border-b border-slate-200 dark:border-slate-700">
      <div className="container mx-auto px-4 py-4">
        <div className="flex items-center space-x-3">
          <div className="bg-gradient-to-br from-primary-500 to-primary-600 p-2 rounded-lg">
            <Bot className="w-6 h-6 text-white" />
          </div>
          <div>
            <h1 className="text-2xl font-bold text-slate-900 dark:text-white">
              Jarvis
            </h1>
            <p className="text-sm text-slate-600 dark:text-slate-400">
              Your Personal AI Assistant
            </p>
          </div>
        </div>
      </div>
    </header>
  )
}
