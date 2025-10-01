import sys
import ctypes
import time
import sdl2
import sdl2.ext
import sdl2.sdlttf
import sdl2.sdlimage

WINDOW_WIDTH = 640
WINDOW_HEIGHT = 480
TARGET_FPS = 60
FRAME_DURATION = 1.0 / TARGET_FPS  # ~0.01667 seconds

def run():
    # Initialize SDL
    if sdl2.SDL_Init(sdl2.SDL_INIT_VIDEO) != 0:
        print("SDL_Init Error:", sdl2.SDL_GetError().decode())
        return -1

    # Initialize SDL_ttf
    if sdl2.sdlttf.TTF_Init() == -1:
        print("TTF_Init Error:", sdl2.sdlttf.TTF_GetError().decode())
        return -1

    # Initialize SDL_image (PNG support)
    if sdl2.sdlimage.IMG_Init(sdl2.sdlimage.IMG_INIT_PNG) == 0:
        print("IMG_Init Error:", sdl2.sdlimage.IMG_GetError().decode())
        return -1

    # Create window
    window = sdl2.SDL_CreateWindow(
        b"PySDL2 Test",
        sdl2.SDL_WINDOWPOS_CENTERED,
        sdl2.SDL_WINDOWPOS_CENTERED,
        WINDOW_WIDTH,
        WINDOW_HEIGHT,
        sdl2.SDL_WINDOW_SHOWN
    )
    if not window:
        print("SDL_CreateWindow Error:", sdl2.SDL_GetError().decode())
        return -1

    # Create renderer
    renderer = sdl2.SDL_CreateRenderer(window, -1, sdl2.SDL_RENDERER_ACCELERATED)
    if not renderer:
        print("SDL_CreateRenderer Error:", sdl2.SDL_GetError().decode())
        return -1

    # ---- Load PNG image ----
    image_surface = sdl2.sdlimage.IMG_Load(b"test.png")
    if not image_surface:
        print("Failed to load image:", sdl2.sdlimage.IMG_GetError().decode())
        return -1

    image_texture = sdl2.SDL_CreateTextureFromSurface(renderer, image_surface)
    sdl2.SDL_FreeSurface(image_surface)

    # Query texture size
    tex_w = ctypes.c_int()
    tex_h = ctypes.c_int()
    sdl2.SDL_QueryTexture(image_texture, None, None, ctypes.byref(tex_w), ctypes.byref(tex_h))

    img_rect = sdl2.SDL_Rect()
    img_rect.x = 100
    img_rect.y = 50
    img_rect.w = tex_w.value
    img_rect.h = tex_h.value

    # ---- Load font and render text ----
    font = sdl2.sdlttf.TTF_OpenFont(b"DejaVuSans.ttf", 24)
    if not font:
        print("Failed to load font:", sdl2.sdlttf.TTF_GetError().decode())
        return -1

    text_surface = sdl2.sdlttf.TTF_RenderUTF8_Blended(
        font, b"Hello PySDL2!", sdl2.SDL_Color(255, 255, 255, 255)
    )
    if not text_surface:
        print("Failed to render text:", sdl2.sdlttf.TTF_GetError().decode())
        return -1

    text_texture = sdl2.SDL_CreateTextureFromSurface(renderer, text_surface)
    text_rect = sdl2.SDL_Rect(50, 400, text_surface.contents.w, text_surface.contents.h)
    sdl2.SDL_FreeSurface(text_surface)

    # ---- Main loop ----
    running = True
    event = sdl2.SDL_Event()

    while running:
        frame_start = time.perf_counter()

        # Event handling
        while sdl2.SDL_PollEvent(ctypes.byref(event)) != 0:
            if event.type == sdl2.SDL_QUIT:
                running = False

        # Clear screen
        sdl2.SDL_SetRenderDrawColor(renderer, 0, 0, 0, 255)
        sdl2.SDL_RenderClear(renderer)

        # Draw image
        sdl2.SDL_RenderCopy(renderer, image_texture, None, ctypes.byref(img_rect))

        # Draw text
        sdl2.SDL_RenderCopy(renderer, text_texture, None, ctypes.byref(text_rect))

        # --- Frame rate control (60 FPS) ---
        frame_end = time.perf_counter()
        elapsed = frame_end - frame_start
        if elapsed < FRAME_DURATION:
            time.sleep(FRAME_DURATION - elapsed)

        # Present frame
        sdl2.SDL_RenderPresent(renderer)


    # ---- Cleanup ----
    sdl2.SDL_DestroyTexture(image_texture)
    sdl2.SDL_DestroyTexture(text_texture)
    sdl2.sdlttf.TTF_CloseFont(font)
    sdl2.SDL_DestroyRenderer(renderer)
    sdl2.SDL_DestroyWindow(window)
    sdl2.sdlimage.IMG_Quit()
    sdl2.sdlttf.TTF_Quit()
    sdl2.SDL_Quit()

    return 0


if __name__ == "__main__":
    sys.exit(run())

