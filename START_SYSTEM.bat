@echo off
REM Start FastAPI backend and React dashboard

echo Starting Dengue Forecast System...
echo.

REM Start API server in a new window
echo [1/2] Starting API server on http://127.0.0.1:8000
start "Dengue API Server" cmd /k "cd %~dp0 && python -m uvicorn api_server:app --host 127.0.0.1 --port 8000"

REM Wait a moment for API to start
timeout /t 3 /nobreak

REM Start dashboard dev server
echo [2/2] Starting Dashboard on http://localhost:5173
cd dashboard
start "Dengue Dashboard" cmd /k "npm run dev"

echo.
echo ======================================
echo System started successfully!
echo ======================================
echo API Server:  http://127.0.0.1:8000
echo Dashboard:   http://localhost:5173
echo API Docs:    http://127.0.0.1:8000/docs
echo ======================================
echo.
