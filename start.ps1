# Quick Start Script for CKD Prediction Web App
# Run this script to set up and launch the application

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  CKD Prediction Web App - Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Navigate to the project directory
$projectPath = "d:\Nirvami - Chronic Kidney Disease Detection\CKD_webapp"
Set-Location $projectPath

Write-Host "[1/4] Checking virtual environment..." -ForegroundColor Yellow

# Create virtual environment if it doesn't exist
if (-not (Test-Path ".\.venv")) {
    Write-Host "Creating virtual environment..." -ForegroundColor Green
    python -m venv .venv
} else {
    Write-Host "Virtual environment already exists." -ForegroundColor Green
}

Write-Host ""
Write-Host "[2/4] Activating virtual environment..." -ForegroundColor Yellow
& .\.venv\Scripts\Activate.ps1

Write-Host ""
Write-Host "[3/4] Installing/upgrading dependencies..." -ForegroundColor Yellow
python -m pip install --upgrade pip
pip install --upgrade numpy
pip install -r requirements.txt

Write-Host ""
Write-Host "[4/4] Starting Flask application..." -ForegroundColor Yellow
Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "  Application will start shortly..." -ForegroundColor Green
Write-Host "  Open: http://127.0.0.1:5000" -ForegroundColor Green
Write-Host "  Press CTRL+C to stop the server" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""

python app.py
