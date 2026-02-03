@echo off
cd /d "%~dp0"
.venv\Scripts\activate
python init_database.py
streamlit run src/app.py
pause