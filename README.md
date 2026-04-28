# ₊ ‧ . ° . ⋆ Triángulo de Sierpinski — Juego del Caos ⋆ . ° . ₊

Aplicación de escritorio que simula la generación del **Triángulo de Sierpinski**
usando el método del **Juego del Caos** con un dado virtual de 6 caras.

---

## ☆ ¿Cómo funciona? ☆

El algoritmo sigue estos pasos en cada iteración:

1. Se definen **3 vértices** del triángulo (A, B, C).
2. Se lanza un **dado virtual** de 6 caras:
   - Caras 1-2 → vértice A
   - Caras 3-4 → vértice B
   - Caras 5-6 → vértice C
3. El punto actual se mueve al **punto medio** entre su posición y el vértice sorteado.
4. Se dibuja ese punto en pantalla.
5. Después de miles de iteraciones, emerge el fractal de Sierpinski de forma natural.

---

## ☆ Requisitos ☆

- Python 3.x (se recomienda 3.8 o superior)
- `tkinter` — incluido por defecto en la instalación estándar de Python
- No se requieren librerías externas

Consulta `requisitos.txt` para más detalles.

---

## ☆ Instalación y ejecución ☆

```bash
# 1. Clona o descarga el archivo sierpinski.py
# 2. Ejecuta la aplicación
python sierpinski.py
```

> En algunos sistemas Linux puede ser necesario instalar tkinter por separado:
> ```bash
> sudo apt-get install python3-tk
> ```

---

## ☆ Controles de la aplicación ☆

| Control | Descripción |
|---|---|
| **▶ Iniciar / ⏸ Pausar** | Inicia o pausa la animación |
| **Paso a paso** | Agrega un punto por clic (con la animación pausada) |
| **✕ Reiniciar** | Limpia el canvas y reinicia los contadores |
| **Velocidad** | Slider que ajusta la velocidad de la animación |
| **pts/tick** | Cuántos puntos se grafican por cada intervalo de tiempo |

---

## ☆ Información en pantalla ☆

- **Iteraciones** — total de puntos generados hasta el momento
- **Dado** — valor del último lanzamiento del dado virtual
- **Vértice** — vértice seleccionado en la última iteración (A, B o C)
- **Estado** — estado actual de la simulación (lista / corriendo / pausado / paso a paso)

---

## ☆ Estructura del proyecto ☆

```
📁 proyecto/
├── sierpinski.py      ← archivo principal (ejecutable)
├── requisitos.txt     ← dependencias del proyecto
└── README.md          ← este archivo
```

---

## ☆ Créditos ☆

Método del Juego del Caos — referencia:
- [Wikipedia: Triángulo de Sierpinski](https://es.wikipedia.org/wiki/Tri%C3%A1ngulo_de_Sierpinski)
- [Numberphile: Chaos Game](https://www.youtube.com/watch?v=kbKtFN71Lfs)
- Se hizo uso de inteligencia artificial para generar partes de este README y requisitos, pero el contenido fue revisado y editado manualmente para asegurar su calidad y precisión.

---

## ☆ Información del proyecto ☆

- **Autor**: Rivera Escoboza Lani
- **Materia**: Simulación de Sistemas para Ingeniería de Software
- **Maestro**: José Humberto Abril García
- **Actividad**: Actividad 6: Triángulo de Sierpinski

---