@echo off
setlocal
echo =========================================================
echo       VTU RESTAURANT BILLING SYSTEM - BUILD & RUN
echo =========================================================

echo [1/2] Checking build folder 'bin'...
if not exist bin mkdir bin

:: 1. Try finding javac/java in current PATH
where javac >nul 2>nul
if %errorlevel% equ 0 (
    set "JAVAC_CMD=javac"
    set "JAVA_CMD=java"
    goto compile
)

:: 2. Check Antigravity / VSCode RedHat extension bundled JDKs
for /f "delims=" %%i in ('dir /b /s "C:\Users\%USERNAME%\.antigravity-ide\extensions\*javac.exe" 2^>nul') do (
    set "JAVAC_CMD=%%i"
    set "JAVA_CMD=%%~dpijava.exe"
    echo Found embedded JDK: !JAVAC_CMD!
    goto compile
)

:: 3. Check Program Files JDK paths
for /d %%i in ("C:\Program Files\Java\jdk*") do (
    if exist "%%i\bin\javac.exe" (
        set "JAVAC_CMD=%%i\bin\javac.exe"
        set "JAVA_CMD=%%i\bin\java.exe"
        goto compile
    )
)

echo [ERROR] No Java compiler (javac) found! Please install JDK 17 or 21.
pause
exit /b 1

:compile
echo [2/2] Compiling Java source files...
"%JAVAC_CMD%" -d bin src/*.java
if %errorlevel% neq 0 (
    echo [ERROR] Compilation failed!
    pause
    exit /b 1
)

echo [SUCCESS] Application compiled successfully!
echo Launching Restaurant Billing System GUI...
echo =========================================================
"%JAVA_CMD%" -cp bin RestaurantBillingApp

pause
