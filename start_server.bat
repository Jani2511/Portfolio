@echo off
title Manthan Portfolio Dev Server
cd /d "%~dp0"
echo ========================================================
echo   Starting Manthan Cinematic Portfolio Dev Server...
echo   URL: http://localhost:5174
echo ========================================================
python tools\serve.py 5174
pause
