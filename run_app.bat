@echo off
set PYTHONPATH=%PYTHONPATH%;%~dp0
cd /d %~dp0
start "" "C:\Users\Tomas\AppData\Local\Microsoft\WindowsApps\PythonSoftwareFoundation.Python.3.12_qbz5n2kfra8p0\python.exe" -m streamlit run app.py --server.headless=true --server.port=8501
exit