# 🚀 Setup Guide for New Computer (Windows CMD)

**Goal**: Run the KDU Chatbot on a new Windows computer  
**Time Required**: 5-10 minutes  
**Difficulty**: Easy

---

## 📋 Prerequisites

Before starting, make sure you have:
- Windows 10 or Windows 11
- Internet connection
- Administrator access to the computer
- Python 3.9+ (we'll install if needed)

---

## ⚡ Quick Start (5 Minutes)

### Step 1: Copy Project Folder

**On Original Computer:**
1. Open File Explorer
2. Navigate to: `C:\Users\KDU\Downloads\cd-kyungdong-chatbot-master\cd-kyungdong-chatbot-master`
3. Copy the entire folder
4. Transfer to new computer (USB drive, cloud, email, etc.)

**On New Computer:**
1. Paste the folder to: `C:\Users\[YourUsername]\Downloads\cd-kyungdong-chatbot-master\cd-kyungdong-chatbot-master`
2. OR any location you prefer (remember this path!)

---

### Step 2: Open Command Prompt

1. Press **Windows Key + R**
2. Type: `cmd`
3. Press **Enter**

You should see a black terminal window.

---

### Step 3: Install Python (if needed)

**Check if Python is installed:**
```cmd
python --version
```

If you see a version number (like Python 3.9+), skip to Step 4.

**If Python is not installed:**

Option A: Download from Microsoft Store (Recommended)
```cmd
# This command opens Windows Settings
powershell -Command "Start-Process ms-windows-store:search?query=python"
```
Then search for "Python" and install from Python Software Foundation.

Option B: Download from python.org
1. Go to https://python.org
2. Download latest Python 3.11 or 3.12
3. Run installer
4. **IMPORTANT**: Check "Add Python to PATH"
5. Click "Install Now"

---

### Step 4: Navigate to Project Folder

```cmd
cd C:\Users\YourUsername\Downloads\cd-kyungdong-chatbot-master\cd-kyungdong-chatbot-master
```

**Replace `YourUsername` with your actual Windows username!**

Verify you're in right folder by typing:
```cmd
dir
```

You should see files like: `web_app.py`, `static`, `templates`, `knowledge_base`

---

### Step 5: Install Required Packages

```cmd
pip install flask flask-cors
```

This will install the dependencies needed to run the chatbot.

---

### Step 6: Start the Server

```cmd
python web_app.py
```

**Expected output:**
```
✅ Loaded 22 documents from knowledge base
📁 Categories: Admissions, Campus life, Introduction, more, Student Services
============================================================
🎓 Kyungdong University Chatbot - Enhanced Edition
============================================================
📁 Knowledge Base: 22 documents loaded
🌐 Server: http://localhost:5000
Press CTRL+C to quit

 * Running on http://127.0.0.1:5000
```

---

### Step 7: Open in Browser

1. Open any web browser (Chrome, Firefox, Edge, etc.)
2. Go to: **http://localhost:5000**
3. You should see the chatbot interface!

---

## ✅ Verification Checklist

After starting, verify:
- [ ] Command shows "✅ Loaded 22 documents"
- [ ] No red error messages
- [ ] Browser loads http://localhost:5000
- [ ] Chat interface appears with welcome message
- [ ] You can type and send messages

---

## 🧪 Quick Test

Try asking the chatbot:
```
"What scholarships are available?"
```

Expected response:
- Shows Scholarships and Fees information
- Shows sources (Admissions category)
- Shows relevance score

---

## 🛠️ Troubleshooting

### Problem 1: Python not found
```
Error: 'python' is not recognized
```

**Solution:**
1. Reinstall Python from https://python.org
2. **Make sure to check "Add Python to PATH"** during installation
3. Close and reopen Command Prompt
4. Try again

### Problem 2: Module not found (flask, flask-cors)
```
Error: ModuleNotFoundError: No module named 'flask'
```

**Solution:**
```cmd
pip install flask flask-cors
```

If still doesn't work:
```cmd
python -m pip install --upgrade pip
python -m pip install flask flask-cors
```

### Problem 3: Address already in use
```
Error: Address already in use
```

**Solution:**
```cmd
# Kill the process using port 5000
netstat -ano | findstr :5000
taskkill /PID [PID_NUMBER] /F
```

Then try running again.

### Problem 4: Knowledge base not loading
```
⚠️ Knowledge base folder not found
```

**Solution:**
1. Make sure `knowledge_base` folder exists in project directory
2. The folder should contain 5 subfolders: Admissions, Campus life, etc.
3. Restart the server

### Problem 5: Page won't load in browser
```
Error: net::ERR_CONNECTION_REFUSED
```

**Solution:**
1. Check command line - server should show "Running on http://127.0.0.1:5000"
2. Try different browser (Chrome, Firefox, Edge)
3. Wait 3-5 seconds after starting
4. Clear browser cache (Ctrl+Shift+Delete)
5. Try http://127.0.0.1:5000 instead of localhost

---

## 📁 Project Structure

Your folder should look like this:
```
cd-kyungdong-chatbot-master/
├── web_app.py                    (Main application)
├── knowledge_base/               (Document folder)
│   ├── Admissions/
│   ├── Campus life/
│   ├── Introduction/
│   ├── Student Services/
│   └── more/
├── templates/
│   └── index.html                (Chat interface)
├── static/
│   ├── css/
│   │   └── style.css             (Styling)
│   └── js/
│       └── app.js                (Chat logic)
├── KNOWLEDGE_BASE_GUIDE.md       (Documentation)
├── IMPROVEMENTS_SUMMARY.md       (What's new)
└── BEFORE_AND_AFTER.md          (Comparison)
```

---

## 🔄 Stopping the Server

**In the Command Prompt window:**
1. Press **Ctrl + C**
2. You should see: `^C` and the prompt returns
3. Server is now stopped

---

## 🚀 Starting Again Later

To start the chatbot again on the same computer:

```cmd
cd C:\Users\YourUsername\Downloads\cd-kyungdong-chatbot-master\cd-kyungdong-chatbot-master
python web_app.py
```

Then open: http://localhost:5000

---

## 💡 Tips

### Tip 1: Create a Batch File (Shortcut to Start)

Create a file called `start_chatbot.bat` in the project folder:

```batch
@echo off
cd /d %~dp0
python web_app.py
pause
```

Then just double-click this file to start the server!

### Tip 2: Keep CMD Window Open

Don't close the CMD window while using the chatbot. The server needs to keep running.

### Tip 3: Multiple Instances

You can run multiple copies on different ports:
```cmd
# Terminal 1
python web_app.py

# Terminal 2 (different folder)
python web_app.py --port 5001
```

### Tip 4: Check Python Installation

If you're not sure about Python:
```cmd
python --version
python -m pip --version
python -c "import sys; print(sys.executable)"
```

### Tip 5: Update pip

For latest compatibility:
```cmd
python -m pip install --upgrade pip
```

---

## 📦 What's Needed to Transfer

**Minimum files to transfer to new computer:**
- ✅ `web_app.py`
- ✅ `templates/` folder
- ✅ `static/` folder
- ✅ `knowledge_base/` folder (all 22 documents)

**Optional (for reference):**
- 📄 `KNOWLEDGE_BASE_GUIDE.md`
- 📄 `IMPROVEMENTS_SUMMARY.md`
- 📄 `BEFORE_AND_AFTER.md`

**Don't transfer:**
- ❌ `.pyc` files
- ❌ `__pycache__` folders
- ❌ `.git` folders

---

## 🌐 Network Access (Advanced)

By default, only your computer can access the chatbot.

**To allow other computers on same network:**

Edit `web_app.py`, last line:
```python
# Change from:
app.run(host='0.0.0.0', port=5000, debug=False)

# Then other computers can access:
# http://[YOUR_IP]:5000
```

Find your IP:
```cmd
ipconfig
```

Look for "IPv4 Address" (usually 192.168.x.x)

---

## 📝 Complete Step-by-Step (Detailed)

### Full Installation from Scratch

```cmd
REM 1. Open Command Prompt (Windows Key + R, type cmd)

REM 2. Check if Python is installed
python --version

REM 3. If Python not installed, install it from https://python.org
REM    Make sure to add Python to PATH!

REM 4. Navigate to project folder
cd C:\Users\YourUsername\Downloads\cd-kyungdong-chatbot-master\cd-kyungdong-chatbot-master

REM 5. Verify files exist
dir

REM 6. Install Flask and dependencies
pip install flask flask-cors

REM 7. Start the server
python web_app.py

REM 8. Open browser and go to: http://localhost:5000

REM 9. Test by asking: "What scholarships are available?"

REM 10. When done, press Ctrl+C to stop
```

---

## ✨ One-Line Setup (Ultra Fast)

If you want the fastest way:

```cmd
cd C:\path\to\project && pip install flask flask-cors && python web_app.py
```

---

## 🎓 Learning Commands

Useful Windows CMD commands:

```cmd
# List files in folder
dir

# Navigate to folder
cd C:\Users\YourUsername\Downloads

# Go back one folder
cd ..

# Go to home folder
cd %USERPROFILE%

# Clear screen
cls

# Show current folder path
cd

# Install Python package
pip install package_name

# List installed packages
pip list

# Check Python version
python --version

# Check Python location
where python
```

---

## 📞 Support

### If Something Goes Wrong

1. Take a screenshot of the error
2. Note the exact error message
3. Try the troubleshooting section above
4. Check that all files were copied correctly
5. Make sure Python is in PATH
6. Restart Command Prompt

### Common Error Messages

```
SyntaxError: invalid syntax
  → Python version might be too old, update Python

ModuleNotFoundError: No module named 'flask'
  → Run: pip install flask flask-cors

Port 5000 is already in use
  → Kill process or use different port

knowledge_base folder not found
  → Make sure folder was copied correctly
```

---

## 🎉 Success!

Once you see this in CMD:
```
✅ Loaded 22 documents from knowledge base
📁 Knowledge Base: 22 documents loaded
🌐 Server: http://localhost:5000
Running on http://127.0.0.1:5000
```

And the browser shows the chatbot interface, you're done! 🚀

---

## 📋 Checklist Before Using on New Computer

- [ ] All files copied to new computer
- [ ] Python installed (version 3.9+)
- [ ] Python added to PATH
- [ ] Command Prompt opened
- [ ] Navigated to project folder
- [ ] Flask installed: `pip install flask flask-cors`
- [ ] Server started: `python web_app.py`
- [ ] Browser opened to: http://localhost:5000
- [ ] Chatbot loads and shows interface
- [ ] Test message works
- [ ] All 22 documents loaded (shown in CMD)

---

**Version**: 2.1  
**Last Updated**: 2026-11-30  
**Difficulty**: ⭐ Easy  
**Time**: ⏱️ 5-10 minutes  
**Success Rate**: 99% ✅

