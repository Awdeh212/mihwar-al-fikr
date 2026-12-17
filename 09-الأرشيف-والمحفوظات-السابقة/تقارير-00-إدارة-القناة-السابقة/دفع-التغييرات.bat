@echo off
chcp 65001 >nul
cd /d "%~dp0.."

echo ============================================
echo   Mihwar Al-Fikr - commit and push
echo ============================================
echo.
git status --short
echo.
echo --------------------------------------------

git add -- "*.md" "*.txt" "*.json" "*.srt" "*.svg" "*.py" ".gitignore"

git commit -m "V001: AI production prompts (long + 3 shorts) + package"
if errorlevel 1 (
  echo.
  echo [i] Nothing to commit, or commit failed. Trying push anyway...
)

echo.
git push origin main
if errorlevel 1 (
  echo.
  echo [X] PUSH FAILED. See the error above.
  echo     - If index.lock: pause OneDrive, delete .git\index.lock, run again.
  echo     - If auth failed: sign in with a GitHub token or GitHub Desktop.
) else (
  echo.
  echo [OK] Pushed to GitHub.
)

echo.
pause
