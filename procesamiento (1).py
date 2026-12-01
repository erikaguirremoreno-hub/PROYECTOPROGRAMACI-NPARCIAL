#Limpiador de signos
def limpiar_signos(texto : str) -> str:
    """Esta funcion regresa el texto pero sin ningun
    signo"""
    signos='!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~¿¡«»“”‘’…–—'
    for char in texto:
        if char in signos:
            texto = texto.replace(char,"")
            texto = texto.lower()
    return texto


"""En esta funcion se buscaron las "stopwords" mas comunes en español en google"""

#Limpiador de stopwords
def limpiar_texto(texto : str) -> str:
    """esta funcion remueve todas las stopwords
    del texto"""
    
    stopwords=["el", "la", "los", "las", "un", "una", "unos", "unas", "lo", "al", "del",
    "a", "ante", "bajo", "cabe", "con", "contra", "de", "desde", "durante", "en",
    "entre", "hacia", "hasta", "mediante", "para", "por", "según", "sin", "so",
    "sobre", "tras", "versus", "vía","y", "e", "ni", "que", "o", "u", "pero", "mas", "sino", "aunque", "porque",
    "pues", "como", "si", "cuando", "mientras", "yo", "tú", "vos", "él", "ella", "ello", "nosotros", "nosotras", "vosotros",
    "vosotras", "ellos", "ellas", "usted", "ustedes", "me", "te", "se", "nos",
    "os", "le", "les", "mí", "ti", "sí", "conmigo", "contigo", "consigo",
    "mi", "mis", "mío", "mía", "míos", "mías", "tu", "tus", "tuyo", "tuya",
    "tuyos", "tuyas", "su", "sus", "suyo", "suya", "suyos", "suyas", "nuestro",
    "nuestra", "nuestros", "nuestras", "vuestro", "vuestra", "vuestros", "vuestras",
    "este", "esta", "esto", "estos", "estas", "ese", "esa", "eso", "esos", "esas",
    "aquel", "aquella", "aquello", "aquellos", "aquellas",
    "qué", "quién", "quienes", "cuál", "cuáles", "cuánto", "cuánta", "cuántos",
    "cuántas", "dónde", "cómo", "cuándo", "cuyo", "cuya", "cuyos", "cuyas",
    "no", "sí", "muy", "más", "menos", "tan", "tanto", "ya", "aún", "todavía",
    "siempre", "nunca", "jamás", "también", "tampoco", "aquí", "ahí", "allí",
    "acá", "allá", "así", "bien", "mal", "casi", "solo", "sólo", "además",
    "incluso", "entonces", "luego", "después", "antes", "ahora", "hoy", "ayer",
    "mañana","algo", "alguien", "algún", "alguno", "alguna", "algunos", "algunas", "nada",
    "nadie", "ningún", "ninguno", "ninguna", "ningunos", "ningunas", "todo",
    "toda", "todos", "todas", "otro", "otra", "otros", "otras", "mismo", "misma",
    "mismos", "mismas", "cada", "cualquier", "cualquiera", "varios", "varias",
    "ambos", "ambas", "demás", "poco", "poca", "pocos", "pocas", "mucho", "mucha",
    "muchos", "muchas", "bastante", "bastantes", "demasiado", "demasiada",
    "demasiados", "demasiadas","ser", "es", "son", "era", "eran", "fue", "fueron", "sido", "siendo", "soy",
    "eres", "somos", "sois", "estar", "está", "están", "estaba", "estaban",
    "estuvo", "estuvieron", "estado", "estando", "estoy", "estás", "estamos",
    "estáis", "haber", "ha", "han", "había", "habían", "hubo", "hubieron",
    "habido", "habiendo", "he", "has", "hemos", "habéis", "hay", "tener", "tiene",
    "tienen", "tenía", "tenían", "tuvo", "tuvieron", "tenido", "teniendo", "tengo",
    "tienes", "tenemos", "tenéis"]
   
    texto = limpiar_signos(texto)
    palabras=texto.lower().split()
    resultado=[]
    for char in palabras:
        if char in stopwords:
            continue   
        resultado.append(char)
    return resultado


#Palabra mas repetida
def top5_palabras (texto : str) -> list:
    """esta funcion regresa las 5 palabras mas repetidas
    dentro de un texto en forma de lista"""
    from collections import Counter

    texto = limpiar_texto(texto)
    top5 = {}
    for i in texto:
        if i not in top5:
            top5[i] = 1
        else:
            top5[i] += 1
    return(Counter(top5).most_common(5))


"""esta funcion utilizo IA para crear un diccionario de palabras positivas,
 negativas y neutras para poder analizar la polaridad de un texto, y asi 
 poder determinar si es positivo, negativo
 
 promt: 
 
 hola gemini me puedes dar como las palabras mas claves no importa que sean
 muchos para saber la diversidad de un texto si positvo neutro o negativo por favor"""

#Diversidad Lexica
def diversidad_lexica(texto : str) -> float:
    """Esta funcion regresa el TTR(Type Token Ratio)
    de el texto (diversidad lexica)"""
    texto = limpiar_texto(texto)
    return round(len(set(texto))/len(texto), 2)

def diccionario_polaridad(texto : str) -> dict:
    """Esta funcion regresa la polaridad dentro de
    un texto y la devuelve en forma de diccionario"""
    
    positivas = {"excelente", "bueno", "buena", "buenos", "buenas", "genial", "increible", 
    "maravilloso", "fantastico", "perfecto", "mejor", "mejores", "optimo", 
    "sobresaliente", "excepcional", "extraordinario", "fabuloso", "magnifico", 
    "estupendo", "brillante", "espectacular", "admirable", "agradable", 
    "encantador", "satisfactorio", "satisfecho", "feliz", "alegre", "contento", 
    "emocionado", "entusiasmado", "orgulloso", "optimista", "esperanzador", 
    "positivo", "util", "eficiente", "eficaz", "rapido", "facil", "sencillo", 
    "comodo", "seguro", "confiable", "fiel", "honesto", "justo", "amable", 
    "atento", "cordial", "servicial", "profesional", "experto", "capaz", 
    "inteligente", "creativo", "innovador", "moderno", "limpio", "ordenado", 
    "bonito", "hermoso", "lindo", "atractivo", "elegante", "barato", "economico", 
    "accesible", "rentable", "valioso", "ganar", "ganancia", "exito", "exitoso", 
    "logro", "lograr", "superar", "avanzar", "progreso", "crecer", "crecimiento", 
    "mejorar", "mejora", "solucion", "solucionar", "resolver", "ayuda", "ayudar", 
    "apoyo", "apoyar", "recomiendo", "recomendado", "recomendable", "encanta", 
    "amo", "amar", "gustar", "gusta", "disfrutar", "disfruto", "divertido", 
    "entretenido", "interesante", "fascinante", "impresionante", "asombroso", 
    "sorprendente", "gratificante", "beneficio", "beneficioso", "ventaja", 
    "favorable", "acierto", "acertado", "correcto", "exacto", "preciso", 
    "claro", "transparente", "estable", "solido", "fuerte", "resistente", 
    "duradero", "calidad", "impecable", "pulcro", "sano", "saludable", "fresco", 
    "rico", "delicioso", "sabroso", "exquisito", "dulce", "suave", "ligero", 
    "tranquilo", "calma", "paz", "armonia", "libertad", "libre", "gratis", 
    "gratuito", "regalo", "premio", "victoria", "triunfo", "campeon", "lider"}
    
    negativas = {"malo", "mala", "malos", "malas", "pesimo", "horrible", "terrible", 
    "espantoso", "desastroso", "nefasto", "deplorable", "lamentable", "patetico", 
    "ridiculo", "absurdo", "estupido", "tonto", "inutil", "ineficiente", 
    "ineficaz", "lento", "tardado", "dificil", "complicado", "complejo", 
    "confuso", "incomodo", "inseguro", "peligroso", "riesgo", "riesgoso", 
    "falso", "mentira", "engano", "enganoso", "fraude", "estafa", "robo", 
    "ladron", "corrupto", "injusto", "grosero", "antipatico", "desagradable", 
    "molesto", "irritante", "fastidioso", "aburrido", "tedioso", "cansado", 
    "agotador", "estresante", "preocupante", "triste", "deprimido", "infeliz", 
    "enojado", "furioso", "molesto", "frustrado", "decepcionado", "decepcion", 
    "insatisfecho", "queja", "quejar", "reclamo", "problema", "error", "falla", 
    "fallo", "fallar", "defecto", "defectuoso", "roto", "danado", "dano", 
    "arruinado", "destruido", "perdida", "perder", "fracaso", "fracasar", 
    "derrota", "peor", "peores", "inferior", "mediocre", "pobre", "escaso", 
    "insuficiente", "limitado", "caro", "costoso", "excesivo", "abuso", 
    "abusivo", "sucio", "desordenado", "feo", "horrendo", "asqueroso", 
    "repugnante", "odio", "odiar", "detesto", "detestar", "aborrecer", 
    "rechazo", "rechazar", "evitar", "nunca", "jamas", "nada", "nadie", 
    "ninguno", "imposible", "incapaz", "incompetente", "negligente", 
    "irresponsable", "impuntual", "retraso", "demora", "cancelado", 
    "cancelar", "suspendido", "prohibido", "ilegal", "culpa", "culpable", 
    "castigo", "multa", "pena", "dolor", "doloroso", "enfermo", "enfermedad", 
    "toxico", "veneno", "basura", "porqueria", "chatarra", "desperdicio", 
    "perdida", "crisis", "caida", "baja", "disminucion", "grave", "critico", 
    "fatal", "mortal", "tragedia", "tragico", "desgracia", "miedo", "temor", 
    "panico", "terror", "amenaza", "violencia", "violento", "agresivo", "guerra"}
    
    neutras = {"informacion", "dato", "datos", "fecha", "hora", "tiempo", "lugar",
    "sitio", "zona", "area", "region", "pais", "ciudad", "calle", "direccion",
    "numero", "cantidad", "total", "porcentaje", "promedio", "media", "rango",
    "medida", "unidad", "valor", "cifra", "resultado", "resultados", "dato",
    "proceso", "procesos", "procedimiento", "paso", "pasos", "etapa", "fase",
    "ciclo", "metodo", "metodologia", "tecnica", "herramienta", "sistema",
    "sistemas", "programa", "aplicacion", "archivo", "documento", "registro",
    "reporte", "informe", "resumen", "lista", "tabla", "grafico", "grafica",
    "categoria", "categorias", "clasificacion", "grupo", "grupos", "conjunto",
    "elemento", "elementos", "componente", "componentes", "parte", "partes",
    "seccion", "capitulo", "articulo", "texto", "parrafo", "frase", "palabra",
    "palabras", "termino", "concepto", "definicion", "ejemplo", "ejemplos",
    "caso", "casos", "situacion", "contexto", "escenario", "condicion",
    "estado", "estatus", "nivel", "grado", "escala", "modo", "forma", "manera",
    "tipo", "tipos", "clase", "clases", "especie", "variedad", "version",
    "modelo", "modelos", "formato", "estructura", "patron", "regla", "norma",
    " criterio", "criterios", "parametro", "variable", "variables", "funcion",
    "funciones", "operacion", "actividad", "actividades", "accion", "acciones",
    "tarea", "tareas", "trabajo", "proyecto", "estudio", "estudios", "analisis",
    "investigacion", "revision", "prueba", "pruebas", "consulta", "solicitud",
    "tramite", "registro", "servicio", "servicios", "producto", "productos",
    "objeto", "objetos", "recurso", "recursos", "material", "materiales",
    "normal", "normales", "regular", "regulares", "estandar", "comun", "comunes",
    "ordinario", "habitual", "frecuente", "general", "generales", "basico",
    "basicos", "medio", "media", "intermedio", "moderado", "moderada",
    "aceptable", "suficiente", "neutro", "neutra", "neutral", "indiferente",
    "igual", "iguales", "similar", "similares", "parecido", "parecida",
    "equivalente", "estable", "estables", "constante", "rutinario", "rutinaria",
    "actual", "actuales", "anterior", "anteriores", "siguiente", "siguientes",
    "inicial", "final", "principal", "secundario", "secundaria", "interno",
    "interna", "externo", "externa", "publico", "publica", "privado", "privada",
    "local", "locales", "nacional", "nacionales", "global", "globales",
    "observacion", "mencion", "referencia", "nota", "notas", "comentario",
    "aviso", "anuncio", "mensaje", "correo", "llamada", "sesion", "reunion"}
    
    texto = limpiar_texto(texto)
    polaridad = {"positiva": 0,"negativa": 0,"neutra": 0}
    for i in texto:
        if i in positivas:
            polaridad["positiva"] += 1
        elif i in negativas:
            polaridad["negativa"] += 1
        elif i in neutras:
            polaridad["neutra"] += 1
    if polaridad["positiva"] > polaridad["negativa"]:
        return f"positiva : puntaje  {polaridad["positiva"]}"
    elif polaridad["negativa"] > polaridad["positiva"]:
        return f"negativa : puntaje  {polaridad["negativa"]}"
    else:
        return f"neutra : puntaje  {polaridad["neutra"]}"

def funciones_procesamiento (texto : str) -> str:
    """Esta funcion regresa los resultados obtenidos
    de todas las funciones de procesamientos"""
    return (
        "Las 5 palabras mas repetidas son : " + str(top5_palabras(texto)) + "\n"
        + "El TTR del texto es: " + str(diversidad_lexica(texto)) + "\n"
        + "La polaridad del texto es " + str(diccionario_polaridad(texto))
        )

