@echo off
cd /d %~dp0
echo Installing all-in-one-infer locally (2-3 GB download, one time)...
py -m venv allin1-env
call allin1-env\Scripts\activate.bat
python -m pip install --upgrade pip
pip install torch torchaudio --index-url https://download.pytorch.org/whl/cpu
pip install all-in-one-infer
echo.
echo DONE. Now drag an MP3 onto analyse-song.bat
pause
