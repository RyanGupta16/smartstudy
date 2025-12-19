# SmartExamPrep Startup Script
# Run this tomorrow to start both frontend and backend

Write-Host "Starting SmartExamPrep..." -ForegroundColor Green

# Kill any existing Node/Python processes
Write-Host "`nCleaning up old processes..." -ForegroundColor Yellow
Stop-Process -Name "node" -Force -ErrorAction SilentlyContinue
Stop-Process -Name "python" -Force -ErrorAction SilentlyContinue
Start-Sleep -Seconds 2

# Start Backend
Write-Host "`nStarting Backend Server..." -ForegroundColor Cyan
$backendPath = "c:\Users\Ryan Gupta\Desktop\STUDY TOOL\smart-exam-prep\backend"
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$backendPath'; venv\Scripts\activate; python main.py"
Start-Sleep -Seconds 5

# Clear Frontend Cache and Start
Write-Host "`nStarting Frontend Server..." -ForegroundColor Cyan
$frontendPath = "c:\Users\Ryan Gupta\Desktop\STUDY TOOL\smart-exam-prep\frontend"
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$frontendPath'; Remove-Item -Path '.next' -Recurse -Force -ErrorAction SilentlyContinue; npm run dev"
Start-Sleep -Seconds 5

Write-Host "`n✓ Services Starting!" -ForegroundColor Green
Write-Host "`nBackend: http://localhost:8000" -ForegroundColor White
Write-Host "Frontend: http://localhost:3000" -ForegroundColor White
Write-Host "`nWait 10 seconds then open: http://localhost:3000/auth/signup`n" -ForegroundColor Yellow
