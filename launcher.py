import os
import subprocess
import sys

# Ruta del Python que usás
PYTHON_PATH = r"C:\Users\Tomas\AppData\Local\Microsoft\WindowsApps\PythonSoftwareFoundation.Python.3.12_qbz5n2kfra8p0\python.exe"

# Ejecutar Streamlit
subprocess.run([
    PYTHON_PATH,
    "-m", "streamlit", "run", "app.py",
    "--server.headless=true",
    "--server.port=8501"
], cwd=os.path.dirname(__file__))