# Puzzle Deslizante 3x3 con Backtracking

## Descripción

Este proyecto implementa un **puzzle deslizante 3x3 (8-puzzle)** que permite al usuario jugar manualmente o resolverlo automáticamente utilizando el algoritmo de **backtracking**.

El sistema está dividido en:

* **Backend (Flask)** 
* **Frontend (HTML + JS)** 

---

##  Lenguajes usados

* Python
* HTML, CSS, JavaScript

---

##  Funcionamiento general

1. El usuario puede:

   * Mezclar el tablero
   * Resolver automáticamente
   * Ver la ruta de solución
   * Usar números o imágenes

2. El frontend envía el estado actual al backend mediante una petición `POST`.

3. El backend calcula la solución usando **backtracking** y devuelve los movimientos.

---

##  Backend (puzzle.py)

###  Estado objetivo

```python
GOAL = (1,2,3,4,5,6,7,8,0)
```

Representa el estado final del puzzle.

---

###  Movimientos posibles

```python
MOVES = {
    "UP": -3,
    "DOWN": 3,
    "LEFT": -1,
    "RIGHT": 1
}
```

Define cómo se mueve el espacio vacío.

---

###  Generación de vecinos

```python
def get_neighbors(state):
```

Genera todos los estados posibles moviendo el espacio vacío.

* Evita movimientos inválidos
* Retorna nuevos estados junto con el movimiento realizado

---

### Algoritmo Backtracking

```python
def backtracking(state, visited, path, depth_limit=160):
```

Funciona así:

1. Si llega al estado objetivo → retorna la solución
2. Si supera el límite de profundidad → se detiene
3. Marca estados visitados
4. Explora recursivamente cada posible movimiento

---

###  Endpoint /solve

```python
@app.route('/solve', methods=['POST'])
```

* Recibe el estado del puzzle
* Ejecuta backtracking
* Devuelve la lista de movimientos en JSON

---

##  Frontend (puzzle.html)

###  Interfaz

* Tablero 3x3 dinámico
* Botones:

  * Mezclar
  * Reiniciar
  * Resolver
  * Ver ruta

---

###  Funciones principales

#### render()

Dibuja el tablero en pantalla.

#### tryMove()

Permite mover fichas si están adyacentes al espacio vacío.

#### shuffle()

Mezcla el tablero aleatoriamente.

#### solvePuzzle()

Envía el estado al backend y anima la solución.

#### animateSolution()

Ejecuta los movimientos paso a paso.

#### getPath()

Muestra la ruta en texto:

```
Arriba → Derecha → Abajo → Izquierda...
```

---

###  Modo imagen

El usuario puede:

* Subir una imagen
* Convertirla en piezas del puzzle

---

##  Algoritmo usado: Backtracking

El backtracking es un algoritmo de búsqueda que:

* Explora todas las posibles soluciones
* Retrocede cuando una opción no funciona

En este proyecto:

* Se usa para encontrar la secuencia de movimientos
* Tiene un límite de profundidad para evitar loops infinitos

---

## Cómo ejecutar el proyecto

1. Instalar dependencias:

```bash
pip install flask
```

2. Ejecutar el servidor:

```bash
python puzzle.py
```

3. Abrir en el navegador:

```
http://127.0.0.1:5000
```

---

##  Evidencia

###  Interfaz inicial

![Interfaz inicial](img/InterfazInicial.png)

###  Puzzle mezclado
![Interfaz inicial](img/PuzzleMezclado.png)


###  Solución automática

![Interfaz inicial](img/SolucionAutomatica.png)

###  Ruta de solución

![Interfaz inicial](img/RutaSolucion.png)

---
