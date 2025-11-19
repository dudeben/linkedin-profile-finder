@echo off
REM LinkedIn Profile Finder - Easy Run Script
REM Drag and drop your CSV file onto this batch file to run

echo.
echo ================================================================================
echo   LinkedIn Profile Finder
echo ================================================================================
echo.

REM Check if a file was dragged onto this script
if "%~1"=="" (
    echo Error: No file provided!
    echo.
    echo HOW TO USE:
    echo   1. Drag your CSV file
    echo   2. Drop it onto this RUN.bat file
    echo   3. The tool will automatically run
    echo.
    echo OR run from command line:
    echo   python linkedin_finder.py your_file.csv
    echo.
    pause
    exit /b 1
)

REM Check if file exists
if not exist "%~1" (
    echo Error: File not found: %~1
    echo.
    pause
    exit /b 1
)

echo Processing: %~1
echo.
echo Starting LinkedIn search...
echo (This may take several minutes depending on file size)
echo.

REM Run the LinkedIn finder script
python linkedin_finder.py "%~1"

REM Check if it completed successfully
if %ERRORLEVEL% EQU 0 (
    echo.
    echo ================================================================================
    echo   SUCCESS! Check the output file in the same folder as your input file.
    echo ================================================================================
    echo.
) else (
    echo.
    echo ================================================================================
    echo   ERROR! Something went wrong. Check the error messages above.
    echo ================================================================================
    echo.
)

pause
