from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import pyautogui
from PIL import Image

# Abre página en pantalla completa
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
chrome_options.add_argument("--start-fullscreen")
driver = webdriver.Chrome(options=chrome_options)
driver.get("https://elgoog.im/dinosaur-game/")
time.sleep(2)

pyautogui.press("up")
time.sleep(4)

# Color de cactus, de día y noche
grey = (83,83,83)
grey_night = (172,172,172)
#Pixel de cactus = 500,900
#Pixel de aves = 414,783

# #Se obtuvo color y coordenadas del punto
# # while True:    
# #     pix = pyautogui.pixel(598,860)
# #     print(pix)
# #     print(pyautogui.position())

# # Detecta si el punto delante del dinosario es gris (hay cactus)
# while True:
#     print(pyautogui.position())
#     if pyautogui.pixelMatchesColor(330, 841, grey) or pyautogui.pixelMatchesColor(385, 841, grey):
#         print("Cactus detectado")
#         #Si es se encuentra algo en suelo, salta.
#         pyautogui.press("up")
#     if pyautogui.pixelMatchesColor(330, 830, grey):
#         print("Cactus detectado 2")
#         #Si es se encuentra algo en suelo, salta.
#         pyautogui.press("up")
#     elif pyautogui.pixelMatchesColor(500, 900, grey_night):
#         print("Cactus detectado")
#         pyautogui.press("up")

#     if pyautogui.pixelMatchesColor(414, 783, grey) or pyautogui.pixelMatchesColor(414, 783, grey_night):
#         #Si encuentra algo volando, se agacha.
#         pyautogui.press("down")

# --- Parámteros de detección (ajustar según pantalla) ---
# region: (left, top, wi3dth, height)
GROUND_ROI = (302, 692, 320, 142)   # zona en frente del dinosaurio para detectar cactus
BIRD_ROI   = (388, 747, 51, 6)   # zona más arriba para detectar aves si quieres agacharte

PIXEL_TOLERANCE = 30    # tolerancia por canal RGB
MIN_COUNT = 120         # AUMENTADO: evita falsos positivos durante saltos
SAMPLE_STEP = 3         # muestreo de píxeles (incremento para velocidad)
JUMP_COOLDOWN = 0.45    # segundos entre saltos para evitar pulsaciones repetidas
# ----------------------------------------------------

def region_has_obstacle(region, targets, tol=PIXEL_TOLERANCE, min_count=MIN_COUNT, step=SAMPLE_STEP):
    """
    Hace una captura de la región y devuelve True si hay al menos `min_count`
    píxeles cuyo color está dentro de la tolerancia de cualquiera de los targets.
    """
    img = pyautogui.screenshot(region=region)  # PIL Image
    pixels = list(img.getdata())
    count = 0
    # muestreamos para mejorar rendimiento
    for i in range(0, len(pixels), step):
        r, g, b = pixels[i]
        for t in targets:
            if abs(r - t[0]) <= tol and abs(g - t[1]) <= tol and abs(b - t[2]) <= tol:
                count += 1
                break
        if count >= min_count:
            return True
    return False

last_jump = 0.0

while True:
    now = time.time()
    
    # Detectar cactus (saltar) — SOLO SALTOS, sin agacharse
    if region_has_obstacle(GROUND_ROI, [grey, grey_night]) and (now - last_jump) >= JUMP_COOLDOWN:
        pyautogui.press("up")
        last_jump = now
    
    time.sleep(0.01)