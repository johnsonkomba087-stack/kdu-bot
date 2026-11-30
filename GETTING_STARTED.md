# 🚀 Getting Started with KDU Chatbot

## Quick Start (2 Minutes)

### 1. Install Dependencies
```bash
cd cd-kyungdong-chatbot-master
pip install flask flask-cors
```

### 2. Run the Application
```bash
python web_app.py
```

### 3. Open in Browser
Navigate to: **http://localhost:5000**

That's it! 🎉

---

## What You'll See

### Welcome Screen
- Beautiful gradient blue-to-purple header
- University branding with logo
- Welcome message and category tiles
- 4 quick-action buttons

### Interactive Features
- **Click Suggestion Buttons** - Get instant responses about:
  - 🎓 Admissions Process
  - 💰 Scholarships
  - 🏫 Campus Facilities  
  - 💵 Tuition Fees

- **Type Custom Questions** - Ask anything about the university
  - Intelligent keyword matching
  - Relevant document sources
  - Instant responses

---

## Understanding the Demo Responses

The chatbot includes pre-built, realistic responses for:

### Admissions
- Requirements, GPA, test scores
- Application step-by-step
- Deadlines and timelines

**Keywords**: admission, admissions, apply, application, requirements, gpa, toefl, ielts

### Scholarships
- Merit-based awards
- Need-based financial aid
- Funding options and costs

**Keywords**: scholarship, scholarships, financial, aid, funding, grants, loans, fees

### Campus Life
- Student facilities
- Housing and dining
- Recreation and activities

**Keywords**: campus, facilities, dorm, housing, dining, library, recreation, sports

### Student Services
- Academic support
- Career development
- Student well-being

**Keywords**: services, advising, career, counseling, tutoring, support, student

---

## Customizing Responses

### Add a New Response Category

Edit `web_app.py` and add to `DEMO_RESPONSES`:

```python
DEMO_RESPONSES = {
    # ... existing categories ...
    'student_life': {
        'keywords': ['clubs', 'activities', 'events', 'organizations'],
        'response': 'Your custom response here...',
        'sources': [
            {
                'text': 'Source information...',
                'title': 'Source Title',
                'relevance': 0.92
            }
        ]
    }
}
```

### Modify Keyword Matching

The `get_response()` function checks if any keywords appear in the user message:

```python
def get_response(message):
    message_lower = message.lower()
    
    # Check each category's keywords
    for category, data in DEMO_RESPONSES.items():
        if any(keyword in message_lower for keyword in data['keywords']):
            return data
    
    # Return default if no match
    return DEMO_RESPONSES['default']
```

You can customize this logic to:
- Use fuzzy matching
- Weight certain keywords higher
- Use NLP/semantic similarity
- Combine multiple categories

---

## Styling & Customization

### Change Colors

Edit `static/css/style.css` root variables:

```css
:root {
    --primary-blue: #2563EB;      /* Main brand color */
    --purple: #8B5CF6;            /* Accent color */
    --dark-blue: #1E3A8A;         /* Dark variant */
    --light-gray: #F3F4F6;        /* Background */
    --success: #10B981;           /* Positive feedback */
}
```

### Customize UI Text

Edit `templates/index.html`:

```html
<h1>Kyungdong University</h1>  <!-- School name -->
<p>Global Campus Assistant</p>  <!-- Tagline -->
```

### Add Your Logo

Replace the emoji in header with your image:

```html
<!-- Current -->
<span class="logo-icon">🎓</span>

<!-- With image -->
<img src="static/images/logo.png" class="logo-icon" alt="University Logo">
```

---

## Deployment Options

### Option 1: Local Development (Current)
```bash
python web_app.py
# Runs on http://localhost:5000
```
Best for: Testing, development, local demonstrations

### Option 2: Windows Service
```bash
# Install NSSM (Non-Sucking Service Manager)
nssm install KDUChatbot "C:\path\to\python.exe" "C:\path\to\web_app.py"
nssm start KDUChatbot
```
Best for: Running continuously on Windows servers

### Option 3: Production with Gunicorn
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 web_app:app
```
Best for: Production servers, multiple worker processes

### Option 4: Docker
```bash
# Build
docker build -t kdu-chatbot .

# Run
docker run -p 5000:5000 kdu-chatbot
```
Best for: Containerized deployment, cloud services

### Option 5: Cloud Deployment
- **Heroku**: `git push heroku main`
- **AWS**: Deploy to EC2 or Elastic Beanstalk
- **Google Cloud**: Deploy to App Engine
- **Azure**: Deploy to App Service

---

## Troubleshooting

### Port Already in Use
```bash
# Windows: Find process using port 5000
netstat -ano | findstr :5000

# Kill the process
taskkill /PID <PID> /F

# Or use different port
python -c "import web_app; web_app.app.run(port=5001)"
```

### Module Not Found: flask
```bash
# Install Flask
pip install flask flask-cors

# Or use requirements file
pip install -r requirements-webapp.txt
```

### CORS Errors
Flask-CORS is already configured in web_app.py:
```python
from flask_cors import CORS
CORS(app)
```
If you still see errors, check browser console for details.

### Chat Not Responding
1. Check browser console (F12 → Console tab)
2. Verify Flask server is running: `python web_app.py`
3. Try refreshing the page
4. Check that you're using `http://localhost:5000` (not https)

---

## Project Files Explained

### Core Application
- **web_app.py** - Flask backend server and routes
- **requirements-webapp.txt** - Python dependencies

### Frontend
- **templates/index.html** - HTML template (Jinja2)
- **static/css/style.css** - Styling and responsive design
- **static/js/app.js** - Chat interaction logic

### Documentation
- **README_WEBAPP.md** - Comprehensive setup guide
- **STYLING_GUIDE.md** - Design system documentation
- **DEPLOYMENT_COMPLETE.md** - Full feature overview
- **GETTING_STARTED.md** - This file

---

## Common Questions

**Q: Do I need an API key?**  
A: No! This version uses pre-built demo responses. No external APIs required.

**Q: Can I add real AI responses?**  
A: Yes! Replace `get_response()` function to call an API like OpenAI, Groq, or Cohere.

**Q: How do I add more responses?**  
A: Edit the `DEMO_RESPONSES` dictionary in web_app.py with new categories.

**Q: Is this mobile-friendly?**  
A: Yes! The CSS includes responsive design for all screen sizes.

**Q: Can I deploy this online?**  
A: Yes! Use any of the options in the Deployment section above.

**Q: How do I make it look different?**  
A: Edit the CSS variables and HTML in templates/index.html.

---

## Next Steps

1. ✅ Run the application and test it
2. 📝 Add your university's information to DEMO_RESPONSES
3. 🎨 Customize colors and styling to match your brand
4. 📱 Test on mobile and tablets
5. 🚀 Deploy to production when ready

---

**Happy Chatting!** 🎉

Need help? Check the other documentation files or examine the source code comments.
