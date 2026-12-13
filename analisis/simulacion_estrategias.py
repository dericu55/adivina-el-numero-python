# ============================================================
# ANÁLISIS DEL SOFTWARE: ¿qué estrategia permite ganar más seguido?
# Simula miles de partidas con tres estrategias en cada nivel del juego
# y compara el porcentaje de victorias y el promedio de intentos.
# Se ejecuta con:  python simulacion_estrategias.py
# ============================================================

import random

# (nombre, número máximo, intentos permitidos): mismos valores que el juego
NIVELES = [("Fácil", 10, 5), ("Medio", 50, 7), ("Difícil", 100, 10)]
PARTIDAS = 20000          # cantidad de partidas simuladas por estrategia y nivel


def estrategia_azar_sin_pistas(minimo, tope, total):
    """Ignora las pistas: adivina cualquier número del rango completo (1 a total)."""
    return random.randint(1, total)


def estrategia_azar_con_pistas(minimo, tope, total):
    """Usa las pistas para reducir el rango, pero elige al azar dentro de él."""
    return random.randint(minimo, tope)


def estrategia_binaria(minimo, tope, total):
    """Búsqueda binaria: siempre prueba el número del medio del rango posible."""
    return (minimo + tope) // 2


ESTRATEGIAS = [
    ("Al azar sin pistas", estrategia_azar_sin_pistas),
    ("Al azar con pistas", estrategia_azar_con_pistas),
    ("Búsqueda binaria", estrategia_binaria),
]


def simular_partida(estrategia, maximo, intentos_max):
    """Juega una partida completa. Devuelve (gano, intentos_usados)."""
    secreto = random.randint(1, maximo)
    minimo, tope = 1, maximo                      # rango que todavía es posible
    for intento_n in range(1, intentos_max + 1):  # for recorre los intentos permitidos
        intento = estrategia(minimo, tope, maximo)
        if intento == secreto:
            return True, intento_n
        if intento < secreto:                     # el secreto es MAYOR: sube el límite inferior
            minimo = max(minimo, intento + 1)
        else:                                     # el secreto es MENOR: baja el límite superior
            tope = min(tope, intento - 1)
    return False, intentos_max


def analizar():
    """Devuelve {estrategia: {nivel: (porcentaje_victorias, promedio_intentos_al_ganar)}}."""
    resultados = {}
    for nombre_est, est in ESTRATEGIAS:
        resultados[nombre_est] = {}
        for nivel, maximo, intentos_max in NIVELES:
            partidas = [simular_partida(est, maximo, intentos_max) for _ in range(PARTIDAS)]
            ganadas = [n for gano, n in partidas if gano]               # comprensión de listas
            pct = len(ganadas) / PARTIDAS * 100
            prom = sum(ganadas) / len(ganadas) if ganadas else 0
            resultados[nombre_est][nivel] = (pct, prom)
    return resultados


def mostrar(resultados):
    print(f"{'Estrategia':<22}{'Nivel':<10}{'% victorias':>13}{'Prom. intentos':>17}")
    print("-" * 62)
    for est, por_nivel in resultados.items():
        for nivel, (pct, prom) in por_nivel.items():
            print(f"{est:<22}{nivel:<10}{pct:>12.1f}%{prom:>17.2f}")


def graficar(resultados, archivo="resultados_estrategias.png"):
    """Genera un gráfico de barras (requiere matplotlib; si no está instalado, se omite)."""
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib no está instalado: se omite el gráfico (pip install matplotlib).")
        return
    niveles = [n for n, _, _ in NIVELES]
    ancho = 0.26
    colores = ["#9CA3AF", "#60A5FA", "#16A34A"]
    fig, ax = plt.subplots(figsize=(9, 5))
    for i, (est, por_nivel) in enumerate(resultados.items()):
        valores = [por_nivel[n][0] for n in niveles]
        barras = ax.bar([x + i * ancho for x in range(len(niveles))], valores, ancho, label=est, color=colores[i])
        ax.bar_label(barras, fmt="%.0f%%", fontsize=9)
    ax.set_xticks([x + ancho for x in range(len(niveles))])
    ax.set_xticklabels(niveles)
    ax.set_ylabel("Partidas ganadas (%)")
    ax.set_ylim(0, 115)
    ax.set_title(f"Porcentaje de victorias según la estrategia ({PARTIDAS:,} partidas por barra)")
    ax.legend(loc="upper center", ncol=3, fontsize=9)
    plt.tight_layout()
    plt.savefig(archivo, dpi=150)
    print(f"Gráfico guardado en {archivo}")


if __name__ == "__main__":
    random.seed(42)                               # semilla fija: los resultados se pueden repetir
    datos = analizar()
    mostrar(datos)
    graficar(datos)
