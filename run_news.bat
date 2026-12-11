
@echo off

cd /d "C:\Users\dell\OneDrive\Documents\python day 100\predict houce price for clg\Personal_News_Digest_Agent"

".\myenv\Scripts\python.exe" fetch_news.py

if errorlevel 1 exit /b 1

".\myenv\Scripts\python.exe" app.py

pause
