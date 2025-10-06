import keyboard  # Librería para escuchar eventos del teclado
import time
import pyperclip
from tkinter import Tk, Label, Frame

# Función para obtener el texto del portapapeles
def get_clipboard():
    return pyperclip.paste()

def type_text(text):
    for char in text:
        keyboard.write(char)  # Escribe directamente cada carácter, incluyendo tildes
        time.sleep(0.00075)

# Función que se ejecuta cuando presionas 'Insert' para pegar el texto
def paste_text():
    print("Tecla Insert presionada")
    text = get_clipboard()  # Obtiene el texto del portapapeles
    type_text(text)  # Escribe el texto

# Registrar el hotkey para 'Insert'
keyboard.add_hotkey('insert', paste_text)

# Interfaz gráfica simple con Tkinter
def start_gui():
    root = Tk()
    root.title("Copiar & Pegar")
    root.geometry("420x220")

    # Título del programa
    title = Label(root, text="Programa Copiar & Pegar", font=("Calibri", 14, "bold"))
    title.pack(pady=10)

    # Instrucciones principales
    instructions = Frame(root)
    instructions.pack(pady=10)

    Label(instructions, text="Instrucciones de uso:", font=("Calibri", 12)).pack(anchor="w")
    Label(instructions, text="1. Copia el texto que deseas pegar.", font=("Calibri", 10)).pack(anchor="w")
    Label(instructions, text="2. Si la pantalla del 'Escritorio Remoto' está maximizada, des-maximícela", font=("Calibri", 10)).pack(anchor="w")
    Label(instructions, text="3. Asegúrate de tener el cursor en el lugar de destino.", font=("Calibri", 10)).pack(anchor="w")
    Label(instructions, text="3. Presiona la tecla 'Insert' para pegar el texto.", font=("Calibri", 10)).pack(anchor="w")

    # Mensaje de estado del programa
    status_label = Label(root, text="El programa está en ejecución...", font=("Calibri", 10, "italic"))
    status_label.pack(pady=10)

    root.mainloop()

# Iniciar la interfaz gráfica
start_gui()
