@echo off
setlocal
set "SCRIPT_DIR=%~dp0"
set "REPO_ROOT=%SCRIPT_DIR%.."
set "VENVPY=%REPO_ROOT%\.venv\Scripts\python.exe"

REM Ensure we run from the repo root so .env is discovered
pushd "%REPO_ROOT%" >NUL

if exist "%VENVPY%" (
  "%VENVPY%" -u "%REPO_ROOT%\mcp_server.py"
) else (
  where py >NUL 2>&1
  if %ERRORLEVEL%==0 (
    py -3 -u "%REPO_ROOT%\mcp_server.py"
  ) else (
    python -u "%REPO_ROOT%\mcp_server.py"
  )
)

popd >NUL
endlocal
