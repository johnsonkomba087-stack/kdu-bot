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
        Search documents using intelligent keyword matching
        Returns only highly relevant documents
        """
        query_lower = query.lower()
        
        # Remove common stop words to improve relevance
        stop_words = {'what', 'is', 'are', 'the', 'a', 'an', 'do', 'does', 'tell', 'me', 'about', 'can', 'you', 'i', 'my', 'for', 'and', 'or', 'in', 'of', 'to', 'that', 'this', 'it', 'available', 'have', 'has', 'with', 'from'}
        query_words = set(word for word in query_lower.split() if len(word) > 2 and word not in stop_words)
        
        # If all words were stop words, use all words
        if not query_words:
            query_words = set(word for word in query_lower.split() if len(word) > 2)
        
        results = []
        
        for doc_id, doc in self.documents.items():
            # Score based on keyword matches in title and content
            title_lower = doc['title'].lower()
            content_lower = doc['content'].lower()
            
            # Calculate title matches (more important)
            title_matches = sum(1 for word in query_words if word in title_lower)
            
            # Calculate content matches (less important)
            content_matches = sum(1 for word in query_words if word in content_lower)
            
            # Only consider if there are strong title matches OR multiple content matches
            if title_matches > 0 or content_matches >= 2:
                # Weight title matches MUCH higher (0.8 vs 0.2)
                relevance = (title_matches * 0.8 + content_matches * 0.2) / max(len(query_words), 1)
                
                # Convert to 60-99% range, but with higher minimum threshold
                relevance_score = min(0.99, 0.6 + (relevance * 0.3))
                
                results.append({
                    'doc_id': doc_id,
                    'title': doc['title'],
                    'category': doc['category'],
                    'content': doc['content'][:200],  # First 200 chars as preview
                    'relevance': relevance_score
                })
        
        # Sort by relevance and return top results ONLY if highly relevant
        results.sort(key=lambda x: x['relevance'], reverse=True)
        
        # Filter to only return highly relevant documents (> 0.65 or 65%)
        # This prevents returning loosely matched documents
        filtered_results = [r for r in results if r['relevance'] > 0.65]
        
        # If no highly relevant results, still return top 1 if it has some relevance
        if not filtered_results and results:
            filtered_results = results[:1]
        
        return filtered_results[:num_results]
    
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

def format_content(content):
    """
    Intelligently format content with bullet points and sections
    Converts text to structured HTML format
    """
    formatted = content.strip()
    
    # Detect and format numbered lists
    formatted = re.sub(
        r'^(\d+)\.\s+(.+?)(?=\n\d+\.|$)',
        r'• \2',
        formatted,
        flags=re.MULTILINE
    )
    
    # Split by common section markers (double newline or lines with ALL CAPS)
    sections = []
    current_section = []
    
    for line in formatted.split('\n'):
        line = line.strip()
        if not line:
            if current_section:
                sections.append('\n'.join(current_section))
                current_section = []
        else:
            current_section.append(line)
    
    if current_section:
        sections.append('\n'.join(current_section))
    
    # Format each section
    formatted_sections = []
    for section in sections:
        if not section:
            continue
        
        lines = section.split('\n')
        
        # Check if this section is a list (has bullet-like content or numbers)
        is_list = any(
            line.strip().startswith(('•', '-', '*', '—', '1.', '2.', '3.', '4.', '5.', '6.', '7.', '8.', '9.'))
            for line in lines
        )
        
        if is_list:
            # Format as bullet list
            bullet_lines = []
            for line in lines:
                line = line.strip()
                # Remove existing bullet/number symbols and standardize
                line = re.sub(r'^[•\-*—\d+\.]+\s*', '', line)
                if line:
                    bullet_lines.append(f"• {line}")
            
            if bullet_lines:
                formatted_sections.append('\n'.join(bullet_lines))
        else:
            # Format as paragraph - join lines
            paragraph = ' '.join(line.strip() for line in lines if line.strip())
            if paragraph:
                formatted_sections.append(paragraph)
    
    return '\n\n'.join(formatted_sections)


def get_response(message):
    """
    Generate response by searching knowledge base and routing to relevant documents
    Only returns specific answers when query matches documents well
    """
    message_lower = message.lower()
    
    # Search knowledge base first
    search_results = kb.search(message, num_results=2)
    
    # Build response from knowledge base
    # Increased threshold from 0.4 to 0.68 to only return highly relevant results
    if search_results and search_results[0]['relevance'] > 0.68:
        # We found highly relevant documents
        response_parts = []
        
        for result in search_results:
            # Get full content from document
            doc = kb.documents[result['doc_id']]
            full_content = doc['content']
            
            # Limit to reasonable length but keep it complete
            if len(full_content) > 1200:
                # Try to cut at a good point
                truncated = full_content[:1200]
                truncated = truncated.rsplit('.', 1)[0] + '.'
            else:
                truncated = full_content
            
            # Format the content intelligently
            formatted = format_content(truncated)
            response_parts.append(formatted)
        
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
        response_text = "I couldn't find specific information about that in our knowledge base. However, I can help you with:\n\n"
        
        # List available categories with bullet points
        categories = []
        for category, doc_ids in kb.categories.items():
            categories.append(f"• **{category}** ({len(doc_ids)} documents)")
        
        response_text += '\n'.join(categories)
        response_text += "\n\nPlease try asking about one of these topics!"
        
        sources = [{
            'source': 'Available Topics',
            'content': f"Our knowledge base contains {len(kb.documents)} documents across {len(kb.categories)} categories",
            'category': 'Help',
            'relevance_score': 0.7,
            'url': '#'
        }]
    
    return {
        'success': True,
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
        if not data:
            return jsonify({
                'response': 'Error: Invalid JSON received',
                'sources': []
            }), 400
        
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
        print(f"❌ Error in /api/chat: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({
            'response': f'Error: {str(e)}',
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
