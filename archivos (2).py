import tkinter
from pathlib import Path
from tkinter import filedialog


def abrir_explorador(titulo="Buscar documento", extensiones=None):
    filtro = extensiones or [("Documentos de texto", "*.txt")]

    ventana = tkinter.Tk()
    ventana.withdraw()
    ventana.wm_attributes("-topmost", True)

    ruta_elegida = filedialog.askopenfilename(title=titulo, filetypes=filtro)
    ventana.destroy()

    return Path(ruta_elegida) if ruta_elegida else None


def confirmar_salida():
    print("No se eligió ningún archivo.")

    while True:
        respuesta = input("Escribe '1' para continuar o '2' para salir: ").strip()
        if respuesta == "2":
            return True
        if respuesta == "1":
            return False
        print("Entrada incorrecta. Ingresa 1 o 2.")


def cargar_texto():
    ejecutando = True
    texto_valido = None

    while ejecutando:
        archivo = abrir_explorador()

        if archivo is None:
            if confirmar_salida():
                print("Programa finalizado.")
                ejecutando = False
            continue

        contenido = archivo.read_text(encoding="utf-8")

        if contenido.strip():
            texto_valido = contenido
            ejecutando = False
        else:
            print("El archivo está vacío o solo tiene espacios. Elige otro.")

    return texto_valido

