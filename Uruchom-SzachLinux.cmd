@echo off
setlocal
cd /d "%~dp0"
set "QDIR=%~dp0.cache\qemu-win"
if not exist "%QDIR%\qemu-system-x86_64w.exe" set "QDIR=%ProgramFiles%\qemu"
if not exist "%QDIR%\qemu-system-x86_64w.exe" goto wsl
if not exist "dist\SzachLinux-0.2.0-amd64.iso" goto missing
powershell.exe -NoProfile -NonInteractive -Command "$ErrorActionPreference='Stop'; $expected=([IO.File]::ReadAllText('dist/SHA256SUMS') -split '\s+')[0]; $f=[IO.File]::OpenRead('dist/SzachLinux-0.2.0-amd64.iso'); try { $h=[Security.Cryptography.SHA256]::Create().ComputeHash($f); if ([BitConverter]::ToString($h).Replace('-','') -ne $expected) { exit 1 } } finally { $f.Dispose() }"
if errorlevel 1 (
  echo Nie udalo sie potwierdzic sumy SHA256 obrazu ISO.
  pause
  exit /b 1
)
start "SzachLinux" "%QDIR%\qemu-system-x86_64w.exe" -name "SzachLinux 0.2.0 - Gambit" -L "%QDIR%\share" -machine pc,accel=tcg -cpu max -smp 2 -m 2048 -vga std -display gtk,gl=off,zoom-to-fit=on -nic none -device qemu-xhci -device usb-kbd -device usb-tablet -drive if=none,id=stick,format=raw,readonly=on,file=dist/SzachLinux-0.2.0-amd64.iso -device usb-storage,drive=stick,bootindex=1 -audiodev none,id=silent -monitor none -serial none
exit /b
:missing
echo Pobierz SzachLinux-0.2.0-amd64.iso do folderu dist.
pause
exit /b 1
:wsl
wsl.exe -d Ubuntu -- bash scripts/preview.sh
if errorlevel 1 pause
