@echo off
cd /d %~dp0
call allin1-env\Scripts\activate.bat
pip install -q imageio-ffmpeg
python -c "import imageio_ffmpeg,subprocess,sys; subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-y','-v','error','-i',sys.argv[1],'song.wav'],check=True)" "%~1"
all-in-one-infer song.wav
echo.
echo JSON is in struct folder next to this file.
pause
