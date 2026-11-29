from procesamiento import funciones_procesamiento
from estadisticas import funciones_estadisticas
from archivos import cargar_texto
texto = cargar_texto()
print(funciones_estadisticas(texto))
print(funciones_procesamiento(texto))
