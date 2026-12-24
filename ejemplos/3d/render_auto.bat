@echo off
chcp 65001 >nul
title Render 3D - WaitWhat (se cierra solo)
cd /d "%~dp0kit"
if not exist "%~dp0trabajos" mkdir "%~dp0trabajos"
set N=0
echo Esperando videos para renderizar. Puedes minimizar esta ventana.
echo Se cierra sola tras 4 horas sin trabajo.
:loop
for %%f in ("%~dp0trabajos\*.txt") do call :job "%%f" "%%~nf"
ping -n 9 127.0.0.1 >nul
set /a N+=1
if %N% lss 1600 goto loop
exit /b
:job
set N=0
for /f "usebackq tokens=1,2 delims=;" %%a in (%1) do (
  echo  %time:~0,5%  Renderizando %%a ...
  call npx.cmd remotion render shorts/%%a/index.ts %%b out/%%a_v1.mp4 --gl=angle --concurrency=2 --crf=16 --timeout=120000 > "%~dp0trabajos\%~2.log" 2>&1
)
move /y %1 "%~dp0trabajos\%~2.hecho" >nul
exit /b
