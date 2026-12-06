# ============================================================
# JUEGO: ADIVINA EL NÚMERO - AVANCE 1 (aprox. 50% del programa)
# Funcionalidades hechas: menú principal, instrucciones,
# selección de dificultad, partida con pistas e intentos limitados.
# Pendientes (Paso 2): estadísticas, mejor puntaje, guardar en archivo,
# jugar de nuevo y modo de dos jugadores.
# ============================================================

import random  # import trae un módulo; random permite generar números aleatorios


def mostrar_menu():
    """Imprime en pantalla las opciones del menú principal."""
    print("\n===== ADIVINA EL NÚMERO =====")  # print() muestra texto; \n deja una línea en blanco antes
    print("1. Jugar")                          # opción 1
    print("2. Instrucciones")                  # opción 2
    print("3. Salir")                          # opción 3


def mostrar_instrucciones():
    """Explica al usuario cómo se juega."""
    print("\n--- Instrucciones ---")
    print("El programa elige un número secreto al azar.")
    print("Usted debe adivinarlo en un número limitado de intentos.")
    print("Después de cada intento le diré si el número secreto es MAYOR o MENOR.")


def elegir_dificultad():
    """Pide al usuario un nivel y devuelve (numero_maximo, intentos_permitidos)."""
    print("\n--- Elija la dificultad ---")
    print("1. Fácil   (número entre 1 y 10, 5 intentos)")
    print("2. Medio   (número entre 1 y 50, 7 intentos)")
    print("3. Difícil (número entre 1 y 100, 10 intentos)")

    while True:                                # bucle: repite hasta que el usuario elija bien
        nivel = input("Nivel: ").strip()       # input() lee texto; strip() quita espacios sobrantes
        if nivel == "1":                       # if/elif/else: decide según el nivel elegido
            return 10, 5                       # return devuelve dos valores y termina la función
        elif nivel == "2":
            return 50, 7
        elif nivel == "3":
            return 100, 10
        else:
            print("Opción inválida. Escriba 1, 2 o 3.")   # si no es válido, el while repite


def pedir_numero(minimo, maximo):
    """Pide un número entero entre minimo y maximo y repite hasta que sea válido."""
    while True:                                # se repite hasta que se haga return
        texto = input(f"Su número ({minimo}-{maximo}): ").strip()  # f"..." inserta variables en el texto

        if not texto.isdigit():                # isdigit() es True si el texto son solo dígitos (0-9)
            print("Error: escriba solo números enteros positivos.")
            continue                           # continue salta al inicio del while sin seguir abajo

        numero = int(texto)                    # int() convierte el texto a número entero

        if numero < minimo or numero > maximo: # "or" es True si se cumple al menos una condición
            print(f"Error: el número debe estar entre {minimo} y {maximo}.")
        else:
            return numero                      # número válido: se devuelve y termina la función


def jugar():
    """Ejecuta una partida completa y devuelve True si el jugador ganó."""
    maximo, intentos_max = elegir_dificultad()           # recibe los dos valores devueltos por la función
    secreto = random.randint(1, maximo)                  # randint(a, b) da un entero al azar entre a y b
    intentos_usados = 0                                  # contador de intentos, empieza en cero

    print(f"\nHe pensado un número entre 1 y {maximo}. ¡Tiene {intentos_max} intentos!")

    while intentos_usados < intentos_max:                # repite mientras queden intentos
        intento = pedir_numero(1, maximo)                # pide un número válido al jugador
        intentos_usados += 1                             # += suma 1 al contador
        restantes = intentos_max - intentos_usados       # calcula cuántos intentos quedan

        if intento == secreto:                           # ¿adivinó?
            print(f"¡Felicidades! Adivinó el {secreto} en {intentos_usados} intento(s).")
            return True                                  # termina la partida indicando victoria
        elif intento < secreto:                          # el intento es menor que el secreto
            print(f"Muy bajo. El número es MAYOR. Intentos restantes: {restantes}")
        else:                                            # si no es igual ni menor, es mayor
            print(f"Muy alto. El número es MENOR. Intentos restantes: {restantes}")

    # Si el while termina sin return, se acabaron los intentos
    print(f"Se acabaron los intentos. El número secreto era {secreto}.")
    return False                                         # indica que el jugador perdió


def main():
    """Función principal: controla el flujo general del programa."""
    while True:                                          # bucle que mantiene el menú activo
        mostrar_menu()                                   # muestra las opciones
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            jugar()                                      # inicia una partida
        elif opcion == "2":
            mostrar_instrucciones()
        elif opcion == "3":
            print("Gracias por jugar. ¡Hasta pronto!")
            break                                        # break rompe el while y termina el programa
        else:
            print("Opción inválida. Intente de nuevo.")


# Este bloque hace que main() solo se ejecute si corres este archivo directamente
if __name__ == "__main__":
    main()                                               # arranca el programa

