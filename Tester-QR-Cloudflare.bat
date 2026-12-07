@echo off
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" (
  ".venv\Scripts\python.exe" Tester-QR-Cloudflare.py
) else (
  py -3 -m pip install certifi
  py -3 Tester-QR-Cloudflare.py
)
pause
