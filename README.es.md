<!-- hide -->

# 🐍 Calidad de código en Python en 4Geeks Academy

> Por [@ehiber](https://github.com/ehiber) y [otros colaboradores](https://github.com/4GeeksAcademy/python-code-quality-exercises/graphs/contributors) de [4Geeks Academy](https://4geeks.com/)

_These instructions are also available in [English](https://github.com/4GeeksAcademy/python-code-quality-exercises/blob/main/README.md) :us:_

<!-- endhide -->

### 8 ejercicios autocorregidos

Tu programa funciona, y el próximo lunes lo continuará otra persona. Aprende a limpiar el código con ruff y pyright sin cambiar lo que hace.

## ¿Qué vas a practicar?

| Ejercicios | Qué practicas |
| ---------- | ------------- |
| `001` | Leer lo que te dice ruff |
| `002-005` | Limpiar imports, líneas, nombres y lo que nadie usa |
| `006` | Escribir docstrings que digan algo |
| `007` | Añadir tipos que pyright pueda comprobar |
| `008` | Limpiar un módulo entero sin cambiar su resultado |

- **Dificultad:** intermedia
- **Duración:** unas 3 horas
- **Antes de empezar:** necesitas funciones, clases, listas y diccionarios, y saber qué es un type hint.

No necesitas clave: los ejercicios no llaman a ningún modelo.

<!-- hide -->

## Instalación en un clic (recomendado)

Abre en [Codespaces](https://codespaces.new/?repo=4GeeksAcademy/python-code-quality-exercises).

> Cuando VS Code esté abierto, LearnPack debería iniciar automáticamente. Si no ocurre, ejecuta `learnpack start` en la terminal.

## Instalación local

1. Asegúrate de tener instalados [Node.js](https://nodejs.org) 18+ y [Python](https://www.python.org) 3.15+.

2. Instala LearnPack, el plugin de Python y las herramientas de testing:

```bash
npm i @learnpack/learnpack -g && learnpack plugins:install @learnpack/python
pip3 install pytest==9.2.0 pytest-testdox==3.1.0 mock ruff==0.17.8 pyright==1.1.414
```

3. Clona este repositorio e inicia los ejercicios:

```bash
git clone https://github.com/4GeeksAcademy/python-code-quality-exercises.git
cd python-code-quality-exercises
learnpack start
```

<!-- endhide -->

## ¿Cómo están organizados los ejercicios?

Cada carpeta de ejercicio contiene:

1. `README.md` / `README.es.md`: las instrucciones (inglés / español).
2. `app.py`: el código inicial. Escribes tu respuesta aquí.
3. `orders.py` en el ejercicio `001`: el código que revisas. No lo cambies.
4. `test.py`: los tests de evaluación automática. No necesitas abrirlo, pero puedes leerlo si te atascas.

Haz clic en **Run** para ejecutar tu `app.py` y en **Test** para evaluarlo.

## Colaboradores

Gracias a [todos los colaboradores](https://github.com/4GeeksAcademy/python-code-quality-exercises/graphs/contributors). ¿Encontraste un error? [Abre un issue](https://github.com/4GeeksAcademy/python-code-quality-exercises/issues/new).
