@echo off
setlocal DisableDelayedExpansion
set "RESULT=1"
set "SIERRA_GAME="
if "%~1"=="" goto detect_python
set SIERRA_GAME=--game "%~1"

:detect_python
where py.exe >nul 2>nul
if errorlevel 1 goto use_python
py -3 -c "import sys; sys.exit(sys.version_info < (3, 9))" >nul 2>nul
if errorlevel 1 goto use_python
py -3 "%~dp0Build_SIERRA.py" --install %SIERRA_GAME%
set "RESULT=%ERRORLEVEL%"
goto finish

:use_python
python -c "import sys; sys.exit(sys.version_info < (3, 9))" >nul 2>nul
if errorlevel 1 goto missing_python
python "%~dp0Build_SIERRA.py" --install %SIERRA_GAME%
set "RESULT=%ERRORLEVEL%"
goto finish

:missing_python
echo Install Python 3.9 or newer and run Install.cmd again.

:finish
pause
exit /b %RESULT%
