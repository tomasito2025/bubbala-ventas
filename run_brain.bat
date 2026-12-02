@echo off
echo Iniciando Bubbala Brain (Backend)...
echo -----------------------------------

:: Intentar instalar dependencias si faltan
echo Verificando e instalando dependencias (usando Python 3.13)...
py -3.13 -m pip install fastapi uvicorn chromadb streamlit groq python-dotenv

:: Intentar con 'py' launcher (version 3.13)
py -3.13 -m uvicorn backend.main:app --reload
if %errorlevel% equ 0 goto end

:: Si falla, intentar con 'python' normal
echo 'py' no funciono, intentando con 'python'...
python -m uvicorn backend.main:app --reload

:end
pause
