Write-Host '🚀 Pornesc MDMI...'

# Activează venv (cu .\)
try {
  & ".\.venv\Scripts\Activate.ps1"
} catch {
  Write-Warning 'Nu pot executa scripturi. Încerc să permit rularea locală...'
  Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned -Force
  & ".\.venv\Scripts\Activate.ps1"
}

# Asigură dependențele minime
pip install fastapi uvicorn --quiet

# Rulează Uvicorn din directorul curent
 = (Get-Location).Path
python -m uvicorn src.app:app --host 127.0.0.1 --port 8000 --reload --app-dir ""
