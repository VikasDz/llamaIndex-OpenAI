# activate_llamaindex.ps1
# Activates existing LlamaIndex Python virtual environment and upgrades pip

Write-Host "Activating LlamaIndex environment..." -ForegroundColor Cyan

# Change path if your project is in a different folder
$envPath = "E:\Gen-AI\llam-index\llamaindex\Scripts\Activate.ps1"

if (Test-Path $envPath) {
    & $envPath
    Write-Host "Virtual environment 'llamaindex' activated!" -ForegroundColor Green
    Write-Host "Upgrading pip..."
    python -m pip install --upgrade pip
} else {
    Write-Host "Environment not found at $envPath" -ForegroundColor Red
    Write-Host "Run setup_llamaindex.ps1 first to create it."
}
