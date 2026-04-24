import pyautogui
import time

# 1. Seleciona o arquivo na área de trabalho
time.sleep(6)
pyautogui.moveTo(x=116, y=40, duration=1)
time.sleep(1)
pyautogui.click()
time.sleep(1)

# 2. Copia o arquivo
pyautogui.hotkey("ctrl", "c")
time.sleep(1)

# 3. Abre o navegador
pyautogui.moveTo(x=39, y=348, duration=1)
time.sleep(1)
pyautogui.doubleClick()
time.sleep(3)

# 4. Maximiza a janela
pyautogui.hotkey("win", "up")
time.sleep(2)

# 5. Digita "gmail.com" na barra de endereço
pyautogui.hotkey("ctrl", "l")
time.sleep(1)
pyautogui.typewrite("gmail.com", interval=0.1)
time.sleep(1)
pyautogui.press("enter")
time.sleep(6)

# 6. Clica em "Novo email"
pyautogui.moveTo(x=89, y=180, duration=1)
pyautogui.click()
time.sleep(2)

# 7. Digita o destinatário
pyautogui.typewrite("rodriguesrafael412@yahoo.com.br",interval=1)
time.sleep(1)
pyautogui.press("enter")
time.sleep(1)
pyautogui.press("tab")
time .sleep(1)

# 8. Digita o assunto
pyautogui.typewrite("Relatorio de janeiro", interval=0.1)
time.sleep(1)
pyautogui.press("tab")
time.sleep(1)

# 9. Cola o arquivo
pyautogui.hotkey("ctrl", "v")
time.sleep(5)

# 10. Envia o email
pyautogui.moveTo(x=992, y=817, duration=1)
time.sleep(2)
pyautogui.click()

