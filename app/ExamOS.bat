@echo off
chcp 65001 >nul
title ExamOS
cd /d "%~dp0"
where node >nul 2>nul || (echo Can cai Node.js 22.12 tro len: https://nodejs.org & pause & exit /b 1)
if not exist node_modules (echo Lan dau chay, dang cai thu vien... & call npm ci --no-fund --no-audit || (echo Cai dat loi. Kiem tra mang roi thu lai. & pause & exit /b 1))
node scripts/start.mjs %*
if errorlevel 1 pause
