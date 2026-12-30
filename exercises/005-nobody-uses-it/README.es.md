# `005` Nadie lo usa

El código que nadie usa también cuesta algo. Bruno lo lee, intenta entenderlo y le da miedo borrarlo.

Ruff encuentra una parte: `F841` es una variable que nadie lee. Otras cosas las encuentras tú: una función que nadie llama, líneas después de un `return` o código antiguo dentro de un comentario. Git guarda la historia, así que no tienes que guardarla en el archivo.

Pero cuidado: **una variable que nadie lee puede esconder una llamada que sí hace algo.**

## 📝 Instrucciones:

1. Ejecuta ruff:

   ```bash
   ruff check exercises/005-nobody-uses-it/app.py
   ```

2. Limpia las dos variables que nadie lee. En una, sobra toda la línea. En la otra, la llamada tiene que quedarse.

3. Borra la función `old_total`, la línea que nunca se ejecuta y el código que está dentro de un comentario.

## 📎 Resultado esperado:

```text
Saved: Teo
Saved: Iris
2 orders, 9 loaves
```

## 💡 Pistas:

+ Antes de borrar la variable de una llamada, pregúntate: ¿qué hace la función, además de devolver un valor?

+ Por eso ruff no arregla `F841` por su cuenta si no añades `--unsafe-fixes`. Una herramienta no siempre puede saber lo que necesitas.
