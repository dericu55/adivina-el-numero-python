# Adivina el Número: entrenamiento del pensamiento lógico en Python

**Proyecto Integrador:** El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas
**Asignatura:** Lógica de Programación

## Datos del proyecto
| | |
|---|---|
| **Integrantes** | Derick Amir Perlaza Carvache |
| **Fecha** | 13/12/2026 |
| **Lenguaje** | Python 3 (sin librerías externas) |

## Objetivo del sistema
Desarrollar un juego de consola que sirva como herramienta sencilla para **practicar el razonamiento lógico**: el jugador debe descubrir un número secreto usando las pistas "mayor" o "menor", con intentos limitados. El sistema guarda el historial de partidas para que cada persona pueda ver su progreso.

## Problema que atiende
Las nuevas tecnologías han cambiado la forma de aprender y de entretenerse, pero muchas aplicaciones son complejas, requieren conexión o no muestran el progreso del usuario. Este proyecto propone una solución **simple, gratuita y que funciona sin internet**, que convierte la práctica de la lógica en un juego con retroalimentación inmediata.

## Funcionalidades
- Menú principal con instrucciones
- Tres niveles de dificultad (rango de números e intentos distintos)
- Pistas de "mayor" o "menor" después de cada intento
- Validación de los datos ingresados (letras, números fuera de rango, opciones inválidas)
- Historial de partidas, estadísticas y mejor puntaje por nivel
- Guardado automático de los datos en un archivo JSON
- Opción de jugar de nuevo sin volver al menú
- Análisis de estrategias mediante simulación (carpeta `analisis`)

## Cómo ejecutarlo
1. Instalar Python 3 (https://www.python.org)
2. Descargar o clonar este repositorio
3. Ejecutar en la terminal:
```
python src/adivina_numero.py
```
Para ejecutar el análisis de estrategias (opcional, el gráfico requiere `pip install matplotlib`):
```
python analisis/simulacion_estrategias.py
```

## Estructura del repositorio
```
├── src/
│   └── adivina_numero.py            # programa principal
├── analisis/
│   ├── simulacion_estrategias.py    # simulación de estrategias de juego
│   └── resultados_estrategias.png   # gráfico de resultados
├── docs/
│   └── diagramas/                   # diagramas de flujo, casos de uso y arquitectura
├── README.md
└── .gitignore
```

## Diagramas
**Casos de uso y arquitectura**

![Casos de uso](docs/diagramas/07_casos_de_uso.png)
![Arquitectura](docs/diagramas/08_arquitectura.png)

**Diagramas de flujo:** `01_menu_principal`, `02_elegir_dificultad`, `03_pedir_numero`, `04_jugar_partida`, `05_registrar_resultado` y `06_cargar_datos` (ver carpeta `docs/diagramas`).

## Integración de las cuatro unidades
| Unidad | Contenido | Dónde se aplica |
|---|---|---|
| 1 | Diagramas y arquitectura de software | Carpeta `docs/diagramas`; el código está organizado en capas (presentación, lógica, datos) |
| 2 | Entorno de desarrollo y control de versiones | Proyecto en GitHub, commits con mensajes descriptivos, `.gitignore` |
| 3 | Estructuras lógicas y repetitivas, comentarios | `if/elif/else`, `while` (menú, validación, intentos), `for` (estadísticas); comentarios en el código |
| 4 | Programación funcional | Funciones puras (`dar_pista`, `calcular_estadisticas`), `lambda`, `map`, `filter`, comprensión de listas, `min`, `sum` |

## Resultados del análisis
Se simularon 20.000 partidas por estrategia y nivel (`analisis/simulacion_estrategias.py`):

| Estrategia | Fácil | Medio | Difícil |
|---|---|---|---|
| Al azar sin usar pistas | 40,8 % | 13,8 % | 9,7 % |
| Al azar usando pistas | 91,5 % | 71,3 % | 87,1 % |
| Búsqueda binaria (probar siempre el número del medio) | 100 % | 100 % | 100 % |

Conclusión: los tres niveles se pueden ganar siempre con una estrategia ordenada, así que el juego premia el razonamiento y no solo la suerte.

![Resultados](analisis/resultados_estrategias.png)

## Impacto en la sociedad
El proyecto muestra cómo una herramienta tecnológica pequeña puede apoyar el aprendizaje, al dar retroalimentación inmediata y registrar el progreso sin necesidad de internet. También deja ver los riesgos de depender solo de la tecnología: un juego no reemplaza la enseñanza guiada, y los datos guardados deben tratarse con cuidado si se agregan nombres de jugadores.

## Limitaciones y mejoras futuras
- Funciona solo en consola y para un único jugador por computadora.
- El archivo de datos no está cifrado ni protegido contra ediciones manuales.
- Mejoras: nombres de jugadores, interfaz gráfica, modo de dos jugadores y sugerencias de estrategia durante la partida.

## Referencias
- Documentación oficial de Python: https://docs.python.org/es/3/
- Módulo `random`: https://docs.python.org/es/3/library/random.html
- Módulo `json`: https://docs.python.org/es/3/library/json.html
- Herramientas de programación funcional (`map`, `filter`, `lambda`): https://docs.python.org/es/3/howto/functional.html
