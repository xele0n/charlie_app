@echo off
echo Installing required packages...
pip install -r requirements.txt

echo.
echo Building executable with PyInstaller...
pyinstaller -F --windowed --name="PodcastConverter" --icon=NONE podcast_converter.py

echo.
echo Build complete! The executable is in the 'dist' folder.
echo You can now share the PodcastConverter.exe file.
pause
