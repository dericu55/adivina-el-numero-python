# ============================================================
# JUEGO: ADIVINA EL NÚMERO - VERSIÓN FINAL (Proyecto Integrador)
# Integra los contenidos de las 4 unidades:
#   U1 Diagramas y arquitectura  -> programa organizado en capas (ver /docs/diagramas)
#   U2 Entorno y control de versiones -> proyecto en GitHub
#   U3 Estructuras lógicas y repetitivas -> if/elif/else, while, for
#   U4 Programación funcional -> funciones puras, lambda, map, filter,
#                                comprensión de listas, sorted/min/sum
# Funcionalidades:
#   - Menú principal, instrucciones y tres niveles de dificultad
#   - Partida con pistas e intentos limitados
#   - Validación de los datos ingresados
#   - Historial, estadísticas y mejor puntaje por nivel
#   - Guardado de datos en un archivo JSON
#   - Opción de jugar de nuevo
# ============================================================

import random   # permite generar el número secreto al azar
import json     # permite guardar y leer datos en formato JSON
import os       # permite construir rutas de archivos y comprobar si existen

# Ruta del archivo de datos: se guarda en la misma carpeta que este programa
ARCHIVO_DATOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "estadisticas.json")

# Nombres de los niveles, en el orden en que se muestran
NIVELES = ["Fácil", "Medio", "Difícil"]

# Mensaje que se muestra según la pista (diccionario: clave -> texto)
MENSAJES_PISTA = {
    "MAYOR": "Muy bajo. El número es MAYOR.",
    "MENOR": "Muy alto. El número es MENOR.",
}


# ------------------------------------------------------------
# CAPA DE DATOS: guardar y cargar el historial en un archivo
# ------------------------------------------------------------

def datos_iniciales():
    """Estructura vacía que se usa la primera vez. 'historial' guarda una entrada por partida."""
    return {"historial": []}


def cargar_datos():
    """Lee el archivo JSON. Si no existe o está dañado, empieza con datos vacíos."""
    if not os.path.exists(ARCHIVO_DATOS):                # primera vez: el archivo aún no existe
        return datos_iniciales()
    try:                                                 # try captura errores sin detener el programa
        with open(ARCHIVO_DATOS, "r", encoding="utf-8") as archivo:   # with cierra el archivo automáticamente
            datos = json.load(archivo)                   # convierte el texto del archivo en un diccionario
        if not isinstance(datos.get("historial"), list): # formato antiguo o inválido
            return datos_iniciales()
        return datos
    except (json.JSONDecodeError, OSError, AttributeError):   # archivo corrupto o error de lectura
        print("Aviso: no se pudo leer el archivo de datos. Se empezará de cero.")
        return datos_iniciales()


def guardar_datos(datos):
    """Escribe el diccionario de datos en el archivo JSON."""
    try:
        with open(ARCHIVO_DATOS, "w", encoding="utf-8") as archivo:   # "w" crea o sobrescribe el archivo
            json.dump(datos, archivo, ensure_ascii=False, indent=4)    # escribe el diccionario como texto
    except OSError:                                      # por ejemplo, si no hay permisos de escritura
        print("Aviso: no se pudieron guardar los datos.")


# ------------------------------------------------------------
# PROGRAMACIÓN FUNCIONAL (Unidad 4)
# Funciones PURAS: no imprimen, no leen datos ni modifican nada fuera de ellas.
# Con la misma entrada siempre devuelven la misma salida, por eso son fáciles de probar.
# ------------------------------------------------------------

def dar_pista(intento, secreto):
    """Compara el intento con el secreto y devuelve 'IGUAL', 'MAYOR' o 'MENOR'."""
    if intento == secreto:
        return "IGUAL"
    return "MAYOR" if intento < secreto else "MENOR"     # expresión condicional en una línea


def filtrar_nivel(historial, nivel):
    """Devuelve solo las partidas de un nivel. filter + lambda."""
    return list(filter(lambda p: p["nivel"] == nivel, historial))


def victorias(historial):
    """Devuelve solo las partidas ganadas. Comprensión de listas."""
    return [p for p in historial if p["gano"]]


def intentos_ganadores(historial, nivel):
    """Lista con los intentos usados en las victorias de un nivel. map + lambda."""
    return list(map(lambda p: p["intentos"], victorias(filtrar_nivel(historial, nivel))))


def mejor_puntaje(historial, nivel):
    """Menor número de intentos con el que se ganó en ese nivel (None si nunca ganó)."""
    intentos = intentos_ganadores(historial, nivel)
    return min(intentos) if intentos else None           # min() devuelve el menor valor de la lista


def promedio_intentos(historial, nivel):
    """Promedio de intentos en las victorias de un nivel (None si nunca ganó)."""
    intentos = intentos_ganadores(historial, nivel)
    return sum(intentos) / len(intentos) if intentos else None   # sum() suma todos los valores


def calcular_estadisticas(historial):
    """Devuelve un resumen (diccionario) con el total de partidas, ganadas, perdidas y porcentaje."""
    total = len(historial)
    ganadas = len(victorias(historial))
    return {
        "partidas": total,
        "ganadas": ganadas,
        "perdidas": total - ganadas,
        "porcentaje": ganadas / total * 100 if total else 0,
    }


def formatear_partida(partida):
    """Convierte una partida (diccionario) en una línea de texto."""
    resultado = "Ganó" if partida["gano"] else "Perdió"
    return f"{partida['nivel']:<8}{resultado:<8}{partida['intentos']} intento(s)"


# ------------------------------------------------------------
# CAPA DE PRESENTACIÓN: menús, mensajes y entrada de datos
# ------------------------------------------------------------

def mostrar_menu():
    """Imprime en pantalla las opciones del menú principal."""
    print("\n===== ADIVINA EL NÚMERO =====")
    print("1. Jugar")
    print("2. Ver estadísticas")
    print("3. Instrucciones")
    print("4. Salir")


def mostrar_instrucciones():
    """Explica al usuario cómo se juega."""
    print("\n--- Instrucciones ---")
    print("El programa elige un número secreto al azar.")
    print("Usted debe adivinarlo en un número limitado de intentos.")
    print("Después de cada intento le diré si el número secreto es MAYOR o MENOR.")
    print("Sus resultados y su mejor puntaje de cada nivel se guardan automáticamente.")


def elegir_dificultad():
    """Pide un nivel y devuelve (nombre, numero_maximo, intentos_permitidos)."""
    print("\n--- Elija la dificultad ---")
    print("1. Fácil   (número entre 1 y 10, 5 intentos)")
    print("2. Medio   (número entre 1 y 50, 7 intentos)")
    print("3. Difícil (número entre 1 y 100, 10 intentos)")

    while True:                                          # repite hasta que el usuario elija un nivel válido
        nivel = input("Nivel: ").strip()
        if nivel == "1":
            return "Fácil", 10, 5                        # return devuelve tres valores a la vez
        elif nivel == "2":
            return "Medio", 50, 7
        elif nivel == "3":
            return "Difícil", 100, 10
        else:
            print("Opción inválida. Escriba 1, 2 o 3.")


def pedir_numero(minimo, maximo):
    """Pide un número entero entre minimo y maximo y repite hasta que sea válido."""
    while True:
        texto = input(f"Su número ({minimo}-{maximo}): ").strip()

        if not texto.isdigit():                          # isdigit() es True solo si todo son dígitos (0-9)
            print("Error: escriba solo números enteros positivos.")
            continue                                     # continue vuelve al inicio del while

        numero = int(texto)                              # convierte el texto a número entero

        if numero < minimo or numero > maximo:           # fuera del rango permitido
            print(f"Error: el número debe estar entre {minimo} y {maximo}.")
        else:
            return numero                                # número válido: sale de la función


def preguntar_si_no(pregunta):
    """Hace una pregunta de sí/no y devuelve True (sí) o False (no)."""
    while True:
        respuesta = input(pregunta + " (s/n): ").strip().lower()   # lower() pasa a minúsculas
        if respuesta == "s":
            return True
        elif respuesta == "n":
            return False
        print("Responda con 's' para sí o 'n' para no.")


def mostrar_estadisticas(historial):
    """Muestra el resumen, el mejor puntaje por nivel y las últimas partidas."""
    print("\n--- Estadísticas ---")
    if len(historial) == 0:                              # aún no se ha jugado nada
        print("Todavía no ha jugado ninguna partida.")
        return

    resumen = calcular_estadisticas(historial)           # función pura: solo calcula, no imprime
    print(f"Partidas jugadas: {resumen['partidas']}")
    print(f"Ganadas: {resumen['ganadas']}  |  Perdidas: {resumen['perdidas']}")
    print(f"Porcentaje de victorias: {resumen['porcentaje']:.1f}%")

    print("\nPor nivel (solo victorias):")
    for nivel in NIVELES:                                # for recorre los tres niveles en orden
        mejor = mejor_puntaje(historial, nivel)
        if mejor is None:
            print(f"  {nivel}: sin victorias todavía")
        else:
            print(f"  {nivel}: mejor {mejor} intento(s), promedio {promedio_intentos(historial, nivel):.1f}")

    print("\nÚltimas partidas:")
    for linea in map(formatear_partida, historial[-5:]):  # map aplica formatear_partida a cada partida
        print("  " + linea)


# ------------------------------------------------------------
# CAPA DE LÓGICA: partida y registro de resultados
# ------------------------------------------------------------

def jugar():
    """Ejecuta una partida y devuelve (gano, intentos_usados, nombre_nivel)."""
    nombre, maximo, intentos_max = elegir_dificultad()
    secreto = random.randint(1, maximo)                  # número secreto al azar entre 1 y maximo
    intentos_usados = 0                                  # contador de intentos

    print(f"\nHe pensado un número entre 1 y {maximo}. ¡Tiene {intentos_max} intentos!")

    while intentos_usados < intentos_max:                # repite mientras queden intentos
        intento = pedir_numero(1, maximo)
        intentos_usados += 1                             # suma 1 al contador
        restantes = intentos_max - intentos_usados
        pista = dar_pista(intento, secreto)              # función pura que compara los números

        if pista == "IGUAL":                             # ¡adivinó!
            print(f"¡Felicidades! Adivinó el {secreto} en {intentos_usados} intento(s).")
            return True, intentos_usados, nombre
        print(f"{MENSAJES_PISTA[pista]} Intentos restantes: {restantes}")   # busca el texto en el diccionario

    # Si el while termina sin return, el jugador se quedó sin intentos
    print(f"Se acabaron los intentos. El número secreto era {secreto}.")
    return False, intentos_usados, nombre


def registrar_resultado(datos, gano, intentos, nivel):
    """Agrega la partida al historial, avisa si es récord y guarda el archivo."""
    anterior = mejor_puntaje(datos["historial"], nivel)  # récord ANTES de agregar esta partida
    datos["historial"].append({"nivel": nivel, "intentos": intentos, "gano": gano})

    # Es récord si ganó y (no había récord o usó menos intentos que el anterior)
    if gano and (anterior is None or intentos < anterior):
        print(f"¡Nuevo récord en nivel {nivel}: {intentos} intento(s)!")

    guardar_datos(datos)                                 # guarda en el archivo para no perder los datos


def main():
    """Función principal: controla el flujo general del programa."""
    datos = cargar_datos()                               # carga el historial guardado al iniciar

    while True:                                          # el menú se repite hasta elegir salir
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            seguir = True                                # bandera que controla "jugar de nuevo"
            while seguir:                                # bucle anidado: repite partidas mientras el jugador quiera
                gano, intentos, nivel = jugar()          # desempaqueta los tres valores devueltos
                registrar_resultado(datos, gano, intentos, nivel)
                seguir = preguntar_si_no("\n¿Desea jugar otra vez?")
        elif opcion == "2":
            mostrar_estadisticas(datos["historial"])
        elif opcion == "3":
            mostrar_instrucciones()
        elif opcion == "4":
            print("Gracias por jugar. ¡Hasta pronto!")
            break
        else:
            print("Opción inválida. Intente de nuevo.")


# main() solo se ejecuta si este archivo se corre directamente
if __name__ == "__main__":
    main()
