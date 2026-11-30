# ⚡ Quick Reference - CMD Commands

## Copy & Paste Ready Commands

---

## 1️⃣ Check Python Installation

```cmd
python --version
```

---

## 2️⃣ Install Python Packages

```cmd
pip install flask flask-cors
```

---

## 3️⃣ Navigate to Project (Change Path as Needed)

```cmd
cd C:\Users\YourUsername\Downloads\cd-kyungdong-chatbot-master\cd-kyungdong-chatbot-master
```

---

## 4️⃣ Verify Files Exist

```cmd
dir
```

You should see: `web_app.py`, `static`, `templates`, `knowledge_base`

---

## 5️⃣ Start the Chatbot Server

```cmd
python web_app.py
```

---

## 6️⃣ Open in Browser

After starting, open: **http://localhost:5000**

---

## 7️⃣ Stop the Server

Press: **Ctrl + C** in Command Prompt

---

---

# 📋 Complete Fresh Start (Copy Entire Block)

```cmd
REM Navigate to project folder
cd C:\Users\YourUsername\Downloads\cd-kyungdong-chatbot-master\cd-kyungdong-chatbot-master

REM Install dependencies
pip install flask flask-cors

REM Start server
python web_app.py
```

Then open browser: http://localhost:5000

---

# 🛠️ Troubleshooting Commands

### Kill Process on Port 5000
```cmd
netstat -ano | findstr :5000
taskkill /PID 1234 /F
```

### Update pip
```cmd
python -m pip install --upgrade pip
```

### Check Python Location
```cmd
where python
```

### List Installed Packages
```cmd
pip list
```

### Test Flask Installation
```cmd
python -c "import flask; print(flask.__version__)"
```

---

# 📁 Folder Structure Check

Your project folder should contain:

```
📁 cd-kyungdong-chatbot-master/
├── 📄 web_app.py                 ✓ Main file
├── 📁 knowledge_base/            ✓ Documents folder
│   ├── 📁 Admissions/
│   ├── 📁 Campus life/
│   ├── 📁 Introduction/
│   ├── 📁 Student Services/
│   └── 📁 more/
├── 📁 templates/
│   └── 📄 index.html
├── 📁 static/
│   ├── 📁 css/
│   └── 📁 js/
└── 📄 *.md files                 (Documentation)
```

---

# 💻 System Requirements

✅ Windows 10 or Windows 11
✅ Python 3.9 or newer
✅ Internet browser (Chrome, Firefox, Edge, etc.)
✅ At least 100 MB free space
✅ Administrator access

---

# ⏱️ Expected Timing

| Step | Time |
|------|------|
| Copy files | 2 min |
| Install Python | 5-10 min |
| Install packages | 1-2 min |
| Start server | 10 sec |
| Open browser | 5 sec |
| **TOTAL** | **~15 min** |

---

# 🎯 Success Indicators

You'll know it's working when you see:

✅ In Command Prompt:
```
✅ Loaded 22 documents from knowledge base
🌐 Server: http://localhost:5000
Running on http://127.0.0.1:5000
```

✅ In Browser:
- Welcome to KDU Assistant
- Chat input box
- Quick buttons (Admissions, Scholarships, etc.)

---

# 🔄 Starting Next Time

```cmd
cd C:\Users\YourUsername\Downloads\cd-kyungdong-chatbot-master\cd-kyungdong-chatbot-master
python web_app.py
```

Then: http://localhost:5000

---

# ❓ Common Issues & Fixes

| Issue | Solution |
|-------|----------|
| `python` not found | Add Python to PATH, restart CMD |
| Flask not found | Run: `pip install flask flask-cors` |
| Port 5000 in use | Run: `netstat -ano \| findstr :5000` |
| Server won't start | Check no errors, check path, restart CMD |
| Browser can't connect | Wait 3 sec, check "Running on" message |
| Knowledge base missing | Check `knowledge_base/` folder exists |

---

# 📝 Important Notes

⚠️ **Keep CMD window open** while using chatbot
⚠️ **Don't close CMD** until done chatting
✅ **Press Ctrl+C** to stop server cleanly
✅ **Can restart anytime** with same command

---

# 🌐 Browser URL Options

```
http://localhost:5000       ✅ Preferred
http://127.0.0.1:5000      ✅ Also works
http://[YOUR_IP]:5000      ✅ For other computers (if host='0.0.0.0')
```

---

# 📞 Need Help?

1. Check **SETUP_NEW_COMPUTER.md** (full guide)
2. Check **TROUBLESHOOTING** section above
3. Verify folder structure is correct
4. Make sure Python is installed
5. Ensure flask is installed: `pip list`

---

**Version**: 2.1  
**Date**: 2026-11-30  
**Use**: For quick reference while setting up on new computer

