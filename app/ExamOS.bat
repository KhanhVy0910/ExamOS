@echo off
chcp 65001 >nul
title ExamOS
cd /d "%~dp0"
where node >nul 2>nul || (echo Can cai Node.js 22.12 tro len: https://nodejs.org & pause & exit /b 1)
rem Danh dau chi duoc ghi khi cai xong tron ven, nen lan cai bi ngat se duoc lam lai
fc /b package-lock.json node_modules\.examos-lock >nul 2>nul && goto run
echo Dang cai thu vien, can mang va co the mat vai phut. Dung dong cua so nay...
call npm ci --no-fund --no-audit
if errorlevel 1 (echo Cai dat loi. Kiem tra mang roi mo lai. & pause & exit /b 1)
copy /y package-lock.json node_modules\.examos-lock >nul
:run
node scripts/start.mjs %*
if errorlevel 1 pause
