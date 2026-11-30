@echo off
REM =========================================
REM  KDU Chatbot - GitHub Push Script
REM =========================================

echo.
echo 🚀 KDU Chatbot - GitHub Push Script
echo =========================================
echo.

REM Get current directory
cd /d "%~dp0"

echo 📁 Working directory: %CD%
echo.

REM Check if git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERROR: Git is not installed or not in PATH
    echo Please install Git from: https://git-scm.com
    pause
    exit /b 1
)

echo ✅ Git found
echo.

REM Check if repository exists
if not exist ".git" (
    echo ❌ ERROR: Not a git repository!
    echo Please run: git init
    pause
    exit /b 1
)

echo ✅ Git repository found
echo.

REM Display current status
echo 📊 Current Status:
echo =========================================
git status --short
echo.

REM Check if there are changes to commit
git status --porcelain | findstr . >nul
if errorlevel 1 (
    echo ✅ No uncommitted changes
) else (
    echo ⚠️  You have uncommitted changes
)

echo.

REM Display remote
echo 🔗 Remote Configuration:
echo =========================================
git remote -v
echo.

REM Display current branch
echo 🌿 Current Branch:
echo =========================================
git rev-parse --abbrev-ref HEAD
echo.

REM Display commits
echo 📝 Recent Commits:
echo =========================================
git log --oneline -5
echo.

REM Ask for confirmation
echo.
echo 🤔 Ready to push to GitHub?
set /p confirm="Enter 'yes' to continue: "

if /i not "%confirm%"=="yes" (
    echo ❌ Push cancelled
    pause
    exit /b 0
)

echo.
echo ⏳ Pushing to GitHub...
echo =========================================
echo.

REM Attempt push
git push -u origin main -v

if errorlevel 1 (
    echo.
    echo ❌ Push failed!
    echo.
    echo Possible issues:
    echo 1. Authentication failed - check your GitHub credentials
    echo 2. Remote not configured - run: git remote add origin [URL]
    echo 3. Network error - check internet connection
    echo 4. Repository doesn't exist - create it on GitHub
    echo.
    echo For help, see: GITHUB_REPO_SETUP.md
    pause
    exit /b 1
)

echo.
echo ✅ Push successful!
echo.
echo 🎉 Your code is now on GitHub!
echo.
echo 🔗 Repository URL:
echo https://github.com/johnsonkomba087-stack/cd-kyungdong-chatbot
echo.
echo Next steps:
echo 1. Visit your repository on GitHub
echo 2. Verify all files are there
echo 3. Share the link with others
echo 4. Create GitHub Pages for documentation
echo.

pause
