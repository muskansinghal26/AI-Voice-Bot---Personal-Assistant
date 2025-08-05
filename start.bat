@echo off
echo Starting AI Voice Bot...
echo.

REM Check if API key is set
python -c "import os; exit(0 if os.getenv('OPENAI_API_KEY') else 1)" 2>nul
if %errorlevel% neq 0 (
    echo.
    echo ⚠️  OpenAI API key not found!
    echo.
    echo Would you like to set it up now? (Y/N)
    set /p choice=
    if /i "%choice%"=="Y" (
        python setup_api_key.py
    )
    echo.
)

python run.py
pause 