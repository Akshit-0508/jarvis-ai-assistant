# 📚 Knowledge Base Guide

## What is the Knowledge Base?

The Knowledge Base is Jarvis's memory system. It stores documents and information that Jarvis can reference when answering your questions. Using vector embeddings and semantic search, Jarvis can find relevant information from your documents and provide accurate, context-aware responses.

## How It Works

```
Your Document → Embedding Model → Vector Database (Pinecone)
                                          ↓
Your Question → Embedding Model → Semantic Search → Top 3 Matches
                                          ↓
                                    LLM (LLaMA) → Answer
```

1. **Document Upload**: Your documents are converted into vector embeddings
2. **Storage**: Embeddings are stored in Pinecone vector database
3. **Query**: When you ask a question, it's also converted to a vector
4. **Search**: Pinecone finds the most semantically similar documents
5. **Response**: LLaMA uses the retrieved context to generate an accurate answer

## What to Add to Your Knowledge Base

### ✅ Great Content for Knowledge Base:

- **Company Information**: Mission, values, team bios, history
- **Product Documentation**: Features, specifications, user guides
- **FAQs**: Common questions and answers
- **Policies & Procedures**: HR policies, workflows, guidelines
- **Meeting Notes**: Summaries, action items, decisions
- **Technical Documentation**: API docs, architecture, code snippets
- **Research Papers**: Key findings, methodologies
- **Personal Notes**: Ideas, learnings, reference materials
- **Project Information**: Requirements, specifications, status updates

### ❌ Less Suitable Content:

- **Very large files** (break them into smaller chunks)
- **Binary data** (images, videos - text only)
- **Highly repetitive content**
- **Sensitive passwords or credentials**

## How to Add Documents

### Method 1: Text Input

1. Navigate to the **📚 Knowledge Base** tab
2. Paste your text into the text area
3. Click **"Add to Knowledge Base"**

**Best for:**
- Copying text from websites
- Pasting meeting notes
- Adding quick reference information

### Method 2: File Upload

1. Navigate to the **📚 Knowledge Base** tab
2. Click **"Upload File"** section
3. Select a file (.txt, .md, .json, .csv)
4. Click **"Upload File"**

**Best for:**
- Documentation files
- Exported notes
- Structured data

### Method 3: API (Advanced)

```python
import requests

# Add a document
response = requests.post('http://localhost:8000/documents', json={
    "content": "Your document text here...",
    "metadata": {
        "source": "documentation",
        "category": "product",
        "date": "2026-02-04"
    }
})

# Upload a file
with open('document.txt', 'rb') as f:
    files = {'file': f}
    response = requests.post(
        'http://localhost:8000/documents/upload',
        files=files
    )
```

## Best Practices

### 📝 Document Formatting

**Do:**
- Use clear, descriptive titles
- Include context and background
- Structure content with headers
- Keep paragraphs focused on one topic
- Include relevant keywords

**Example:**
```markdown
# Product Name: SuperWidget Pro

## Overview
SuperWidget Pro is an advanced widget management system designed for...

## Key Features
- Feature 1: Automated processing with 99% accuracy
- Feature 2: Real-time synchronization across devices
- Feature 3: Advanced analytics and reporting

## Technical Specifications
- Platform: Web-based, mobile apps (iOS/Android)
- Performance: Processes 1000 widgets/second
- Integration: REST API, webhooks, SDKs
```

### 🎯 Chunking Strategy

Break large documents into logical sections:

**Instead of uploading a 50-page manual as one document:**
```
❌ company_manual.txt (50 pages, all topics)
```

**Do this:**
```
✅ 01_company_overview.txt
✅ 02_hr_policies.txt
✅ 03_benefits_information.txt
✅ 04_remote_work_guidelines.txt
✅ 05_time_off_policy.txt
```

### 🏷️ Metadata

Add meaningful metadata to help organize and track:

```json
{
  "source": "Company Wiki",
  "category": "HR",
  "department": "People Operations",
  "date": "2026-02-04",
  "author": "HR Team",
  "version": "2.1"
}
```

### 🔄 Keep It Updated

- Remove outdated information
- Update documents when policies change
- Version your documents
- Regular content audits

## Example Documents

### Example 1: Team Member Bio

```markdown
# Sarah Chen - Senior Product Manager

## Role & Responsibilities
Sarah leads the product team, focusing on roadmap planning, user research, 
and feature prioritization. She works closely with engineering and design 
teams to deliver user-centric solutions.

## Contact
- Email: sarah.chen@company.com
- Slack: @sarahchen
- Office: Building A, Floor 3

## Expertise
- Product strategy and vision
- User experience design
- Agile methodologies
- Data-driven decision making

## Current Projects
- Mobile app redesign (Q1 2026)
- Customer feedback system
- Analytics dashboard v3.0
```

### Example 2: Product Feature

```markdown
# Feature: Advanced Analytics Dashboard

## Description
The Advanced Analytics Dashboard provides real-time insights into system 
performance, user behavior, and business metrics.

## Access
Available to: Premium and Enterprise customers
Location: Settings > Analytics > Dashboard

## Key Metrics
1. Daily Active Users (DAU)
2. Conversion Rate
3. Revenue Trends
4. System Performance
5. User Engagement Score

## How to Use
1. Navigate to the Analytics section
2. Select date range (7, 30, or 90 days)
3. Choose metrics to display
4. Export data as CSV or PDF

## Technical Details
- Updates: Real-time (< 5 second delay)
- Data retention: 2 years
- API access: Available via REST API
- Customization: Widget configuration supported
```

### Example 3: Process Documentation

```markdown
# Expense Reimbursement Process

## Overview
Employees can submit expense reports for business-related purchases and 
receive reimbursement within 7-10 business days.

## Eligible Expenses
- Travel (flights, hotels, rental cars)
- Client meals and entertainment
- Office supplies
- Professional development
- Technology equipment (pre-approved)

## Submission Process
1. Collect receipts for all expenses
2. Log into expense portal (expenses.company.com)
3. Create new expense report
4. Attach digital receipts (PDF or image)
5. Select expense categories
6. Add business justification
7. Submit for manager approval

## Approval Workflow
1. Manager review (1-2 days)
2. Finance review (1-2 days)
3. Payment processing (5-7 days)

## Important Notes
- Submit within 30 days of purchase
- Receipts required for expenses over $25
- International expenses: include currency conversion
- Per diem rates: $75/day for meals

## Questions?
Contact: finance@company.com or Slack #expense-help
```

## Querying Your Knowledge Base

### Effective Questions

**Good Questions:**
- ✅ "What are our company's core values?"
- ✅ "How do I submit an expense report?"
- ✅ "What features does SuperWidget Pro include?"
- ✅ "Who is the product manager for the mobile app?"

**Less Effective:**
- ❌ "Tell me everything" (too broad)
- ❌ "What's the password?" (shouldn't store sensitive data)
- ❌ "Is it good?" (needs more context)

### Tips for Better Results

1. **Be Specific**: Ask about particular topics or documents
2. **Use Keywords**: Include terms that likely appear in your documents
3. **Provide Context**: Mention the domain or category
4. **Follow Up**: Ask clarifying questions to dig deeper

### Example Conversation

```
You: What are the eligibility requirements for expense reimbursement?

Jarvis: Based on the expense reimbursement documentation, eligible expenses 
include:
- Travel (flights, hotels, rental cars)
- Client meals and entertainment
- Office supplies
- Professional development
- Technology equipment (requires pre-approval)

Important requirements:
- Submit within 30 days of purchase
- Receipts required for expenses over $25
- Manager approval needed

Sources: expense_reimbursement_process.txt

You: What's the typical turnaround time?

Jarvis: The total reimbursement process typically takes 7-10 business days:
- Manager review: 1-2 days
- Finance review: 1-2 days  
- Payment processing: 5-7 days

You'll receive payment after all approval steps are complete.
```

## Managing Your Knowledge Base

### View Statistics

Visit the API documentation to see:
- Total documents stored
- Vector database size
- Index statistics

```bash
# Using curl
curl http://localhost:8000/documents

# Or visit in browser
http://localhost:8000/docs
```

### Delete Documents

Use the API to remove outdated content:

```python
import requests

# Delete by document ID
document_id = "abc-123-xyz"
response = requests.delete(f'http://localhost:8000/documents/{document_id}')
```

### Bulk Operations

For adding multiple documents:

```python
import requests
import os

documents_folder = "knowledge_base_docs"

for filename in os.listdir(documents_folder):
    if filename.endswith('.txt'):
        with open(os.path.join(documents_folder, filename), 'r') as f:
            content = f.read()
            
            response = requests.post(
                'http://localhost:8000/documents',
                json={
                    "content": content,
                    "metadata": {
                        "source": filename,
                        "uploaded": "2026-02-04"
                    }
                }
            )
            print(f"Uploaded: {filename}")
```

## Troubleshooting

### "Vector store not available"

**Problem**: Pinecone API key not configured

**Solution**:
1. Get API key from https://www.pinecone.io/
2. Edit `backend/.env`
3. Set `PINECONE_API_KEY=your_key_here`
4. Restart backend: `python main.py`

### "No relevant documents found"

**Problem**: Your question doesn't match document content

**Solutions**:
- Rephrase using keywords from your documents
- Ensure you've uploaded relevant content
- Try broader questions first, then narrow down

### "Embeddings taking too long"

**Problem**: Large documents or slow processing

**Solutions**:
- Break large documents into smaller chunks
- Upgrade to a faster embedding model
- Check your internet connection (if using cloud embeddings)

### "Upload failed"

**Problem**: File format or size issues

**Solutions**:
- Ensure file is .txt, .md, .json, or .csv
- Check file encoding (use UTF-8)
- Split very large files into smaller pieces

## Advanced Tips

### 1. Semantic Chunking

Split documents at natural boundaries:
```
Section Headers → Individual Documents
Each FAQ → Separate Document
Each Product → Own Document
```

### 2. Metadata Filtering (Future Enhancement)

Plan your metadata structure for future filtering:
```json
{
  "department": "engineering",
  "access_level": "internal",
  "type": "technical_doc",
  "version": "2.0"
}
```

### 3. Regular Maintenance

- Weekly: Review and update critical docs
- Monthly: Audit for outdated content
- Quarterly: Reorganize and optimize

### 4. Testing Your Knowledge Base

After uploading documents, test with sample questions:
```
✓ Can Jarvis find specific facts?
✓ Can Jarvis synthesize information from multiple docs?
✓ Are the sources cited correctly?
✓ Does Jarvis indicate when information isn't available?
```

## Performance Optimization

### Embedding Model Selection

Current: `all-MiniLM-L6-v2` (384 dimensions)
- Fast and efficient
- Good for general use
- English language optimized

Alternatives:
- `all-mpnet-base-v2` - Better accuracy, slower
- `paraphrase-multilingual` - Multi-language support

### Index Configuration

Pinecone settings (in `vector_store.py`):
- **Metric**: Cosine similarity (best for semantic search)
- **Dimension**: 384 (matches embedding model)
- **Cloud**: AWS (configurable)

## Privacy & Security

### Best Practices

1. **Don't Store**: Passwords, API keys, credentials
2. **Be Careful With**: Personal data, financial information
3. **Safe to Store**: Documentation, processes, public information

### Data Location

- Vector embeddings: Pinecone cloud
- Original documents: Can be deleted after embedding
- Metadata: Stored with vectors

### Access Control

Currently single-user. For multi-user:
- Add authentication to API
- Implement role-based access
- Consider document-level permissions

## Getting Help

1. **Check Logs**: Backend terminal for errors
2. **API Docs**: http://localhost:8000/docs
3. **Test Script**: Run `python backend/test_api.py`
4. **Health Check**: http://localhost:8000/health

## Next Steps

1. **Start Small**: Add 5-10 diverse documents
2. **Test Queries**: Ask questions about your content
3. **Refine**: Update documents based on results
4. **Scale Up**: Add more content as needed
5. **Iterate**: Continuously improve based on usage

---

**Happy Knowledge Building! 🚀**

For more information, see:
- [Main README](README.md)
- [Setup Guide](SETUP_GUIDE.md)
- [API Documentation](http://localhost:8000/docs)
