from procesamiento import limpiar_texto

#Conteo de Oraciones
def num_oraciones(texto : str ) -> int:
    """esta funcion regresa el numero de oraciones
    que tiene un texto"""
    texto = texto.replace("!",".")
    texto = texto.replace("?",".")
    texto = texto.replace("...",".")
    return (texto.count("."))

#Conteo de palabras
def num_palabras(texto : str) -> int:
    """esta funcion regresa el numero de palabras 
    dentro de un texto"""
    texto = len(texto.split())
    return texto

#conteo total de caracteres con espacios
def conteo_char(texto : str) -> int:
    """Esta funcion regresa el numero de caracteres
    que contiene un texto (incluyendo withespaces)"""
    texto = len(texto)
    return texto


#conteo total de caracteres sin espacios
def conteo_nochar(texto: str) -> int:
    """esta funcion regresa el numero de caracteres
    que contiene un texto (sin withespaces)"""
    for char in texto:
        if char.isspace():
            texto = texto.replace(char,"")
    return len(texto)


#Longitud promedio de palabras
def longitud_promedio_palabras(texto : str) -> float:
    """esta funcion regresa la longitud promedio de las palabras
    dentro de un texto"""
    from procesamiento import limpiar_texto
    texto = limpiar_texto(texto)
    caracteres = 0
    for palabra in texto:
        caracteres += len(palabra)
    promedio = caracteres / len(texto)
    return round(promedio, 2)

#Longitud promedio de oraciones
def longitud_promedio_oraciones(texto : str) -> float:
    """esta funcion regresa la longitud promedio de las oraciones
    dentro de un texto"""
    oraciones = texto.split(".")
    caracteres_o = 0
    for oracion in oraciones:
        caracteres_o += len(oracion)
    promedio_o = round(caracteres_o / len(oraciones), 2)
    return promedio_o
#Todas los resultados de las funciones
def funciones_estadisticas(texto: str) -> str:
    """Esta funcion regresa los resultados calculados
    en las funciones estadisticas"""
    return (
        "numero de oraciones: " + str(num_oraciones(texto)) + "\n"
        + "numero de palabras: " + str(num_palabras(texto)) + "\n"
        + "numero de caracteres: " + str(conteo_char(texto)) + "\n"
        + "numero de caracteres sin withespaces: " + str(conteo_nochar(texto)) + "\n"
        + "longitud promedio de palabras: " + str(longitud_promedio_palabras(texto)) + " letras" + "\n"
        + "longitud promedio de oraciones: " + str(longitud_promedio_oraciones(texto)) + " palabras"
    )
