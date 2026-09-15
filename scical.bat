@echo off
cd /d "%USERPROFILE%\Documents\local_projects\scical"
call conda activate calculator
python runapp.py
pause