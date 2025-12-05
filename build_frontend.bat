@echo off
REM Build script for Vue.js frontend (Windows)

echo Building Vue.js frontend...
cd frontend
call npm install
call npm run build
echo Frontend build complete! Output is in app\backend\ui\dist\

