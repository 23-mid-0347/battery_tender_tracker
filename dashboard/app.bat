@echo off
cd /d "%~dp0"
echo Starting Battery Tender Dashboard...

:: Start Streamlit
start "" cmd /k "streamlit run battery_tender_tracker\dashboard\app.py && exit"

:: Wait briefly for Streamlit to initialize
timeout /t 3 >nul

:: Open browser manually
start http://localhost:8501
