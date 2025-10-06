import keyboard
import time
import pyperclip
from tkinter import Tk, Label, Frame
from pynput import mouse

# Función para obtener el texto del portapapeles
def get_clipboard():
    return pyperclip.paste()

# Función para escribir en el portapapeles
def set_clipboard(text):
    pyperclip.copy(text)

def type_text(text):
    for char in text:
        keyboard.write(char)  # Escribe directamente cada carácter, incluyendo tildes
        time.sleep(0.00075)

def on_click(x, y, button, pressed):
    if button == mouse.Button.middle and pressed:  # Verifica si se presionó la rueda del ratón
        text = get_clipboard() # Obtiene el texto del portapapeles
        type_text(text)


# Función para iniciar el listener de clics en un hilo separado
def start_mouse_listener():
    with mouse.Listener(on_click=on_click) as listener:
        listener.join()


# Escuchar eventos del ratón
mouse_listener = mouse.Listener(on_click=on_click)
mouse_listener.start()


# Interfaz gráfica simple con Tkinter
def start_gui():
    root = Tk()
    root.title("Copiar & Pegar")
    root.geometry("335x200")

    # Título del programa
    title = Label(root, text="Programa Copiar & Pegar", font=("Calibri", 14, "bold"))
    title.pack(pady=10)

    # Instrucciones principales
    instructions = Frame(root)
    instructions.pack(pady=10)

    Label(instructions, text="Instrucciones de uso:", font=("Calibri", 12)).pack(anchor="w")
    Label(instructions, text="1. Copia el texto que deseas pegar.", font=("Calibri", 10)).pack(anchor="w")
    Label(instructions, text="2. Asegúrate de tener el cursor en el lugar de destino.", font=("Calibri", 10)).pack(anchor="w")
    Label(instructions, text="3. Haz clic en la rueda del ratón para pegar el texto.", font=("Calibri", 10)).pack(anchor="w")

    # Mensaje de estado del programa
    status_label = Label(root, text="El programa está en ejecución...", font=("Calibri", 10, "italic"))
    status_label.pack(pady=10)

    root.mainloop()

# Iniciar la interfaz gráfica
start_gui()
