#!/bin/sh

export LD_LIBRARY_PATH="/mnt/SDCARD/App/XK-SDL2-640x480/sdl_bench_gh_gl_v0.4/sdl_bench/lib/:/mnt/SDCARD/App/XK-SDL2-640x480/sdl2/:/config/lib/"
export PYSDL2_DLL_PATH="/mnt/SDCARD/App/XK-SDL2-640x480/sdl_bench_gh_gl_v0.4/sdl_bench/lib"

export SDL_VIDEODRIVER=mmiyoo
export SDL_AUDIODRIVER=mmiyoo
export EGL_VIDEODRIVER=mmiyoo
export SDL_MMIYOO_DOUBLE_BUFFER=1

/mnt/SDCARD/App/XK-SDL2-640x480/python3.10/bin/python3.10 new.py  >> /mnt/SDCARD/App/XK-SDL2-640x480/run.txt 2>&1
