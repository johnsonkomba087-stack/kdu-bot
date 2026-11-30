# KDU Chatbot - Professional Web Application

## 🎓 Overview

A modern, professional AI-powered chatbot for Kyungdong University Global Campus. Built with Flask and pure HTML/CSS (no Streamlit sidebars or exposed API keys).

**Features:**
- ✨ Beautiful, responsive modern UI
- 🤖 AI-powered responses using Groq API
- 📚 RAG (Retrieval-Augmented Generation) for knowledge base
- 🔒 Secure API calls (no exposed keys in frontend)
- 📱 Mobile-responsive design
- ⚡ Fast and lightweight
- 🎨 Professional gradient styling
- 💬 Real-time chat interface

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- pip or uv package manager
- GROQ API Key (get one at https://console.groq.com)

### Installation

1. **Clone or download the repository:**
   ```bash
   cd cd-kyungdong-chatbot-master
   ```

2. **Install dependencies:**
   ```bash
   pip install flask flask-cors groq python-dotenv requests beautifulsoup4 sentence-transformers
   ```

3. **Set up environment variables:**
   
   **Option A: Create `.env` file (recommended):**
   ```
   GROQ_API_KEY=your_api_key_here
   ```

   **Option B: Set system environment variable:**
   ```bash
   # Windows (PowerShell)
   $env:GROQ_API_KEY="your_api_key_here"
   
   # Linux/Mac
   export GROQ_API_KEY="your_api_key_here"
   ```

4. **Run the application:**
   ```bash
   python web_app.py
   ```

5. **Open in browser:**
   ```
   http://localhost:5000
   ```

---

## 📁 Project Structure

```
cd-kyungdong-chatbot-master/
├── web_app.py                 # Flask application entry point
├── static/
│   ├── css/
│   │   └── style.css         # Professional styling
│   └── js/
│       └── app.js            # Frontend chat logic
├── templates/
│   └── index.html            # Main page template
├── src/
│   ├── chatbot_rag.py        # RAG chatbot logic
│   ├── knowledge_base.py     # Knowledge base loader
│   └── ...
├── .env                       # Environment variables (create this)
└── STYLING_GUIDE.md          # Design documentation
```

---

## 🎨 Design Features

### Color Scheme
- **Primary Blue:** `#1f4788` - University brand color
- **Purple Accent:** `#667eea` - Interactive elements
- **Green:** `#4CAF50` - Success/Sources
- **Gradients:** Smooth color transitions

### Components

#### Header
- Professional gradient background
- University branding with icon
- Tagline and features display

#### Chat Interface
- Clean message display (user vs assistant)
- Smooth animations
- Source attribution
- Relevance scoring

#### Input Section
- Large, accessible input field
- Send button with hover effects
- Quick suggestion buttons
- Mobile-optimized

#### Responsive Design
- Works on desktop, tablet, and mobile
- Touch-friendly buttons
- Automatic layout adjustment
- Smooth scrolling

---

## 🔌 API Endpoints

### POST `/api/chat`
Send a message to the chatbot.

**Request:**
```json
{
    "message": "What are the admission requirements?",
    "history": []
}
```

**Response:**
```json
{
    "success": true,
    "response": "Here are the admission requirements...",
    "sources": [
        {
            "source": "Admissions Page",
            "content": "To apply to Kyungdong University...",
            "category": "Admissions",
            "relevance_score": 0.85,
            "url": "https://..."
        }
    ]
}
```

### GET `/api/status`
Check chatbot initialization status.

**Response:**
```json
{
    "initialized": true
}
```

---

## 🛠️ Configuration

### Flask Settings
Edit `web_app.py` to modify:
- **Debug mode:** Line 72 (`debug=False`)
- **Host:** `0.0.0.0` (accessible from other machines)
- **Port:** `5000`

### UI Customization
Modify `static/css/style.css`:
- Colors (search for `--primary-blue`, `--purple`, etc.)
- Fonts (search for `font-family`)
- Spacing (search for `--radius-*`, `padding`, `margin`)
- Animations (search for `@keyframes`)

---

## 📋 Chatbot Topics

The assistant can answer questions about:
- 🎓 **Admissions** - Application process, requirements
- 💰 **Scholarships** - Financial aid, grants
- 🏫 **Campus Life** - Facilities, activities
- 👨‍🎓 **Student Services** - Support, resources
- 🌍 **International Programs** - Exchange options
- 💼 **Career Support** - Job placement, internships

---

## 🔐 Security

✅ **API keys are NOT stored in frontend**
- Keys stored securely in backend environment
- Frontend makes AJAX requests to backend
- No sensitive data exposed in HTML/JS/CSS

✅ **CORS enabled for cross-origin requests**
- Configured in Flask app
- Safe for modern browsers

✅ **Error handling**
- User-friendly error messages
- Sensitive errors logged on server only

---

## 📱 Mobile Responsive

The application is fully responsive:
- **Desktop:** Full-width optimal layout
- **Tablet:** Adjusted spacing and fonts
- **Mobile:** Single-column layout, large touch targets

Test with browser DevTools (F12 → Toggle Device Toolbar)

---

## 🐛 Troubleshooting

### "API Key not found" error
- Ensure `.env` file exists in project root
- Check GROQ_API_KEY is set correctly
- Restart the Flask app after changing .env

### Chat returns 500 error
- Check server logs in terminal
- Verify API key is valid
- Ensure knowledge base files exist in `src/`

### Styling looks broken
- Clear browser cache (Ctrl+Shift+Delete)
- Verify `static/css/style.css` exists
- Check browser console for CSS errors (F12)

### Chat input not responding
- Check browser console for JavaScript errors
- Verify Flask server is running
- Check network tab in DevTools

---

## 📚 Knowledge Base

The chatbot learns from:
- Official Kyungdong University website
- Stored documents in `src/knowledge_base.py`
- Vector embeddings via Sentence Transformers

To add new knowledge:
1. Update `load_knowledge_base()` in `src/knowledge_base.py`
2. Restart the Flask application
3. The RAG system will automatically index new content

---

## 🚀 Deployment

### Local Testing
```bash
python web_app.py
```

### Production Deployment (Gunicorn)
```bash
# Install Gunicorn
pip install gunicorn

# Run with Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 web_app:app
```

### Docker Deployment
Create `Dockerfile`:
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
ENV GROQ_API_KEY=${GROQ_API_KEY}
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "web_app:app"]
```

Build and run:
```bash
docker build -t kdu-chatbot .
docker run -e GROQ_API_KEY=your_key -p 5000:5000 kdu-chatbot
```

---

## 📊 Browser Support

✅ Chrome 90+
✅ Firefox 88+
✅ Safari 14+
✅ Edge 90+
✅ Mobile browsers (iOS Safari, Chrome Mobile)

---

## 🎯 Future Enhancements

- [ ] User authentication/profiles
- [ ] Chat history persistence
- [ ] Dark mode toggle
- [ ] Multiple language support
- [ ] Voice input/output
- [ ] Email notifications
- [ ] Admin dashboard
- [ ] Analytics and insights
- [ ] Integration with student portal
- [ ] Webhook support

---

## 📄 License

© 2026 Kyungdong University. All rights reserved.

---

## 🤝 Support

For issues or questions:
1. Check the Troubleshooting section above
2. Review the STYLING_GUIDE.md for design details
3. Check server logs for detailed error messages
4. Ensure all dependencies are installed correctly

---

## 📝 Notes

- The application uses Groq's FREE Gemma 2 9B model (ultra-fast)
- Requires GROQ_API_KEY to function
- No data is stored permanently (stateless design)
- Supports context in conversation history
- Fully responsive and accessible

---

**Happy Chatting! 🎓✨**
