"""
Flask web application for Kyungdong University Chatbot
Enhanced version with knowledge base document loading
"""

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import os
import sys
from pathlib import Path
from datetime import datetime
import re

app = Flask(__name__, template_folder='templates', static_folder='static')
CORS(app)

# ============================================================================
# KNOWLEDGE BASE LOADER
# ============================================================================

class KnowledgeBase:
    """Load and manage documents from knowledge base folder"""
    
    def __init__(self, kb_path='knowledge_base'):
        self.kb_path = Path(kb_path)
        self.documents = {}
        self.categories = {}
        self.load_documents()
    
    def load_documents(self):
        """Load all .txt files from knowledge base folder"""
        if not self.kb_path.exists():
            print(f"⚠️ Knowledge base folder not found at {self.kb_path}")
            return
        
        for text_file in self.kb_path.rglob('*.txt'):
            try:
                # Read file content
                with open(text_file, 'r', encoding='utf-8') as f:
                    content = f.read().strip()
                
                # Get category from folder name
                relative_path = text_file.relative_to(self.kb_path)
                category = str(relative_path.parts[0]) if len(relative_path.parts) > 1 else 'General'
                
                # Get document title from filename
                title = text_file.stem.replace('_', ' ')
                
                # Store document
                doc_id = f"{category}_{title}"
                self.documents[doc_id] = {
                    'title': title,
                    'category': category,
                    'content': content,
                    'path': str(text_file),
                    'size': len(content)
                }
                
                # Track categories
                if category not in self.categories:
                    self.categories[category] = []
                self.categories[category].append(doc_id)
                
            except Exception as e:
                print(f"❌ Error loading {text_file}: {e}")
        
        print(f"✅ Loaded {len(self.documents)} documents from knowledge base")
        print(f"📁 Categories: {', '.join(self.categories.keys())}")
    
    def search(self, query, num_results=2):
        """
        Search documents using keyword matching
        Returns relevant documents with relevance scores
        """
        query_lower = query.lower()
        query_words = set(query_lower.split())
        
        results = []
        
        for doc_id, doc in self.documents.items():
            # Score based on keyword matches in title and content
            title_lower = doc['title'].lower()
            content_lower = doc['content'].lower()
            
            # Calculate relevance score
            title_matches = sum(1 for word in query_words if word in title_lower)
            content_matches = sum(1 for word in query_words if word in content_lower)
            
            # Weight title matches higher
            relevance = (title_matches * 0.7 + content_matches * 0.3) / (len(query_words) + 1)
            
            if relevance > 0:
                results.append({
                    'doc_id': doc_id,
                    'title': doc['title'],
                    'category': doc['category'],
                    'content': doc['content'][:200],  # First 200 chars as preview
                    'relevance': min(0.99, 0.6 + relevance)  # Convert to 60-99% range
                })
        
        # Sort by relevance and return top results
        results.sort(key=lambda x: x['relevance'], reverse=True)
        return results[:num_results]
    
    def get_category_info(self, category):
        """Get all documents from a specific category"""
        if category not in self.categories:
            return []
        
        docs = []
        for doc_id in self.categories[category]:
            doc = self.documents[doc_id]
            docs.append({
                'title': doc['title'],
                'category': doc['category'],
                'content': doc['content'][:300]
            })
        return docs


# Initialize knowledge base
kb = KnowledgeBase()

# ============================================================================
# RESPONSE GENERATION
# ============================================================================

CATEGORY_KEYWORDS = {
    'Admissions': ['admission', 'apply', 'application', 'requirement', 'enroll', 'entrance', 'entry', 'process', 'documents required'],
    'Scholarships': ['scholarship', 'financial', 'aid', 'funding', 'fee', 'fee', 'grant', 'loan', 'payment', 'cost', 'tuition'],
    'Campus life': ['campus', 'facility', 'club', 'activity', 'student', 'dorm', 'housing', 'dining', 'facility', 'lab'],
    'Student Services': ['service', 'career', 'counseling', 'support', 'center', 'health', 'advising', 'job'],
    'Introduction': ['about', 'kdu', 'kyungdong', 'university', 'global', 'president', 'why', 'faculty', 'staff', 'recruitment'],
    'more': ['calendar', 'schedule', 'grading', 'timetable', 'dorm', 'rules', 'dining', 'policy']
}

def get_response(message):
    """
    Generate response by searching knowledge base and routing to relevant documents
    """
    message_lower = message.lower()
    
    # Search knowledge base first
    search_results = kb.search(message, num_results=2)
    
    # Build response from knowledge base
    if search_results and search_results[0]['relevance'] > 0.4:
        # We found relevant documents
        response_parts = []
        
        for result in search_results:
            # Get full content from document
            doc = kb.documents[result['doc_id']]
            full_content = doc['content']
            
            # Limit to reasonable length but keep it complete
            if len(full_content) > 1000:
                # Try to cut at a good point
                truncated = full_content[:1000]
                truncated = truncated.rsplit('.', 1)[0] + '.'
            else:
                truncated = full_content
            
            response_parts.append(truncated)
        
        response_text = "Based on our knowledge base:\n\n" + "\n\n".join(response_parts)
        
        # Format sources
        sources = [
            {
                'source': result['title'],
                'content': result['content'],
                'category': result['category'],
                'relevance_score': result['relevance'],
                'url': f"knowledge_base/{result['category']}/{result['title'].replace(' ', '_')}.txt"
            }
            for result in search_results
        ]
    else:
        # No good matches - provide helpful message
        response_text = "I couldn't find a direct match in our knowledge base. "
        response_text += "However, I can help you with information about:\n\n"
        
        # List available categories
        for category, doc_ids in kb.categories.items():
            response_text += f"- **{category}** ({len(doc_ids)} documents)\n"
        
        response_text += "\nPlease try asking about one of these topics!"
        
        sources = [{
            'source': 'Available Topics',
            'content': f"Our knowledge base contains {len(kb.documents)} documents across {len(kb.categories)} categories",
            'category': 'Help',
            'relevance_score': 0.7,
            'url': '#'
        }]
    
    return {
        'response': response_text,
        'sources': sources
    }


# ============================================================================
# FLASK ROUTES
# ============================================================================

@app.route('/')
def index():
    """Serve the main chat interface"""
    return render_template('index.html')


@app.route('/api/chat', methods=['POST'])
def chat():
    """
    Chat API endpoint
    Receives: JSON with 'message' field
    Returns: JSON with 'response' and 'sources'
    """
    try:
        data = request.get_json()
        message = data.get('message', '').strip()
        
        if not message:
            return jsonify({
                'response': 'Please type a message to get started!',
                'sources': []
            }), 200
        
        # Get response from knowledge base
        result = get_response(message)
        
        return jsonify(result), 200
    
    except Exception as e:
        return jsonify({
            'response': f'Error processing request: {str(e)}',
            'sources': []
        }), 500


@app.route('/api/knowledge-base', methods=['GET'])
def get_knowledge_base_info():
    """
    Get information about loaded knowledge base
    """
    return jsonify({
        'total_documents': len(kb.documents),
        'categories': {
            category: len(docs) 
            for category, docs in kb.categories.items()
        },
        'documents': [
            {
                'title': doc['title'],
                'category': doc['category'],
                'size': doc['size']
            }
            for doc in kb.documents.values()
        ]
    }), 200


# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'Internal server error'}), 500


# ============================================================================
# MAIN
# ============================================================================

if __name__ == '__main__':
    print("=" * 60)
    print("🎓 Kyungdong University Chatbot - Enhanced Edition")
    print("=" * 60)
    print(f"📁 Knowledge Base: {len(kb.documents)} documents loaded")
    print(f"🌐 Server: http://localhost:5000")
    print(f"⏰ Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    print("\n🚀 Starting Flask server...\n")
    
    app.run(host='0.0.0.0', port=5000, debug=False)
