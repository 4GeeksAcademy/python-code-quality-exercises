# `002` Ordena los imports

Los imports son lo primero que lee Bruno. Le dicen qué necesita el módulo. Si uno no se usa, busca algo que no existe.

El orden habitual tiene grupos separados por una línea vacía: primero, la biblioteca estándar de Python, y después, las librerías que instalas. Dentro de cada grupo, van en orden.

## 📝 Instrucciones:

1. Quita los imports que nadie usa.

2. Pon el resto en orden, un módulo en cada línea.

3. Hazlo primero **a mano**. Después mira lo que haría ruff, sin cambiar el archivo:

   ```bash
   ruff check exercises/002-tidy-imports/app.py --select I,F401 --diff
   ```

## 📎 Resultado esperado:

```text
Opening day: 2027-03-01
Trays: 4
```

El programa muestra lo mismo que antes.

## 💡 Pistas:

+ Antes de borrar un import, busca su nombre en el resto del archivo.

+ Ruff pone las líneas `import ...` antes de las líneas `from ... import ...`, salvo que el proyecto diga otra cosa.
