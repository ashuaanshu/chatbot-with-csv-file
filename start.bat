@echo off
cd /d %~dp0
cmd /k "env\Scripts\activate.bat && python main.py"