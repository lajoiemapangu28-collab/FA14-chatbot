@echo off
setlocal
cd /d "%~dp0"
if not exist "%LOCALAPPDATA%\INNOVA" mkdir "%LOCALAPPDATA%\INNOVA"
echo Configuration locale de la cle Cloudflare INNOVA.
echo Utilisez EXACTEMENT la meme valeur que le secret INNOVA_API_KEY du Worker.
echo Ne partagez jamais cette cle.
powershell -NoProfile -Command "$s=Read-Host 'Cle Cloudflare INNOVA_API_KEY' -AsSecureString; $b=[Runtime.InteropServices.Marshal]::SecureStringToBSTR($s); try { $v=[Runtime.InteropServices.Marshal]::PtrToStringBSTR($b); if ([string]::IsNullOrWhiteSpace($v)) {throw 'Cle vide'}; [IO.File]::WriteAllText((Join-Path $env:LOCALAPPDATA 'INNOVA\recap-key.txt'), $v.Trim(), (New-Object Text.UTF8Encoding($false))); Write-Host 'Cle enregistree sur ce PC.' } finally { [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($b) }"
if errorlevel 1 echo La configuration a echoue.
pause
