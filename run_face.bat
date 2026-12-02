@echo off
echo Iniciando Bubbala Face (Frontend)...
echo ----------------------------------

:: Intentar instalar dependencias si faltan
echo Verificando e instalando dependencias (usando Python 3.13)...
py -3.13 -m pip install streamlit requests

:: Intentar con 'py' launcher (version 3.13)
py -3.13 -m streamlit run app.py
if %errorlevel% equ 0 goto end

:: Si falla, intentar con 'python' normal
echo 'py' no funciono, intentando con 'python'...
python -m streamlit run app.py

:end
pause
