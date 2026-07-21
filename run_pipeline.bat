@echo off

echo ====================================
echo Starting YouTube ETL Pipeline...
echo ====================================

cd /d "C:\Users\vombravalli shankar\Downloads\new_youtube_extraction"

call venv\Scripts\activate

python main.py

echo.
echo ====================================
echo Pipeline execution completed.
echo ====================================

pause