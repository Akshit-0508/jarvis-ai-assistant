'use client'

import { useState, useRef } from 'react'
import axios from 'axios'
import { Upload, FileText, CheckCircle, AlertCircle } from 'lucide-react'

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

export default function DocumentUploader() {
  const [text, setText] = useState('')
  const [file, setFile] = useState<File | null>(null)
  const [status, setStatus] = useState<'idle' | 'uploading' | 'success' | 'error'>('idle')
  const [message, setMessage] = useState('')
  const fileInputRef = useRef<HTMLInputElement>(null)

  const handleTextUpload = async (e: React.FormEvent) => {
    e.preventDefault()
    
    if (!text.trim()) {
      setStatus('error')
      setMessage('Please enter some text')
      return
    }

    setStatus('uploading')

    try {
      await axios.post(`${API_BASE_URL}/documents`, {
        content: text,
        metadata: {
          source: 'manual_entry',
          timestamp: new Date().toISOString()
        }
      })

      setStatus('success')
      setMessage('Document added to knowledge base successfully!')
      setText('')
      
      setTimeout(() => setStatus('idle'), 3000)
    } catch (error) {
      console.error('Error uploading document:', error)
      setStatus('error')
      setMessage('Failed to upload document. Please try again.')
    }
  }

  const handleFileUpload = async () => {
    if (!file) {
      setStatus('error')
      setMessage('Please select a file')
      return
    }

    setStatus('uploading')

    try {
      const formData = new FormData()
      formData.append('file', file)

      await axios.post(`${API_BASE_URL}/documents/upload`, formData, {
        headers: {
          'Content-Type': 'multipart/form-data'
        }
      })

      setStatus('success')
      setMessage(`File "${file.name}" uploaded successfully!`)
      setFile(null)
      if (fileInputRef.current) {
        fileInputRef.current.value = ''
      }
      
      setTimeout(() => setStatus('idle'), 3000)
    } catch (error) {
      console.error('Error uploading file:', error)
      setStatus('error')
      setMessage('Failed to upload file. Please try again.')
    }
  }

  return (
    <div className="max-w-4xl mx-auto space-y-6">
      {/* Status Message */}
      {status !== 'idle' && (
        <div
          className={`p-4 rounded-lg flex items-center space-x-2 ${
            status === 'success'
              ? 'bg-green-100 dark:bg-green-900 text-green-800 dark:text-green-100'
              : status === 'error'
              ? 'bg-red-100 dark:bg-red-900 text-red-800 dark:text-red-100'
              : 'bg-blue-100 dark:bg-blue-900 text-blue-800 dark:text-blue-100'
          }`}
        >
          {status === 'success' && <CheckCircle className="w-5 h-5" />}
          {status === 'error' && <AlertCircle className="w-5 h-5" />}
          <span>{message || 'Uploading...'}</span>
        </div>
      )}

      {/* Text Upload */}
      <div className="bg-white dark:bg-slate-800 rounded-lg shadow-lg p-6">
        <h2 className="text-xl font-semibold text-slate-900 dark:text-white mb-4 flex items-center space-x-2">
          <FileText className="w-6 h-6 text-primary-500" />
          <span>Add Text Document</span>
        </h2>
        
        <form onSubmit={handleTextUpload} className="space-y-4">
          <textarea
            value={text}
            onChange={(e) => setText(e.target.value)}
            placeholder="Paste your document text here..."
            rows={10}
            className="w-full px-4 py-3 rounded-lg border border-slate-300 dark:border-slate-600 bg-white dark:bg-slate-900 text-slate-900 dark:text-slate-100 focus:outline-none focus:ring-2 focus:ring-primary-500"
          />
          
          <button
            type="submit"
            disabled={status === 'uploading'}
            className="w-full px-6 py-3 bg-primary-500 hover:bg-primary-600 text-white rounded-lg font-medium transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {status === 'uploading' ? 'Adding...' : 'Add to Knowledge Base'}
          </button>
        </form>
      </div>

      {/* File Upload */}
      <div className="bg-white dark:bg-slate-800 rounded-lg shadow-lg p-6">
        <h2 className="text-xl font-semibold text-slate-900 dark:text-white mb-4 flex items-center space-x-2">
          <Upload className="w-6 h-6 text-primary-500" />
          <span>Upload File</span>
        </h2>
        
        <div className="space-y-4">
          <div className="border-2 border-dashed border-slate-300 dark:border-slate-600 rounded-lg p-8 text-center">
            <input
              ref={fileInputRef}
              type="file"
              accept=".txt,.md,.json,.csv"
              onChange={(e) => setFile(e.target.files?.[0] || null)}
              className="hidden"
              id="file-upload"
            />
            <label
              htmlFor="file-upload"
              className="cursor-pointer flex flex-col items-center space-y-2"
            >
              <Upload className="w-12 h-12 text-slate-400" />
              <span className="text-slate-600 dark:text-slate-400">
                {file ? file.name : 'Click to upload or drag and drop'}
              </span>
              <span className="text-sm text-slate-500 dark:text-slate-500">
                TXT, MD, JSON, or CSV
              </span>
            </label>
          </div>
          
          {file && (
            <button
              onClick={handleFileUpload}
              disabled={status === 'uploading'}
              className="w-full px-6 py-3 bg-primary-500 hover:bg-primary-600 text-white rounded-lg font-medium transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {status === 'uploading' ? 'Uploading...' : 'Upload File'}
            </button>
          )}
        </div>
      </div>

      {/* Info */}
      <div className="bg-blue-50 dark:bg-blue-900/20 border border-blue-200 dark:border-blue-800 rounded-lg p-4">
        <h3 className="font-semibold text-blue-900 dark:text-blue-100 mb-2">
          💡 How it works
        </h3>
        <p className="text-sm text-blue-800 dark:text-blue-200">
          Upload documents to build Jarvis's knowledge base. The system will convert your documents into vector embeddings 
          and store them in Pinecone. When you ask questions, Jarvis will retrieve relevant context from these documents 
          to provide more accurate and personalized responses.
        </p>
      </div>
    </div>
  )
}
