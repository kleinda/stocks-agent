
@echo off
REM ===============================
REM Git Auto Push Script
REM ===============================

cd /d C:\CHAT_GPT_PROJECTS\Stocks_agent

echo Adding files...
git add .

echo Committing changes...
git commit -m "Auto update"

echo Pushing to GitHub...
git push origin main

echo Done.
pause
