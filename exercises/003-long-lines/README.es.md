# `003` Líneas largas

Una línea de 130 caracteres obliga a Bruno a moverse de un lado a otro. Pero cortarla en cualquier sitio tampoco le ayuda. **El objetivo es que se lea mejor, no solo que sea más corta.**

Tienes tres herramientas:

| Herramienta | Cuándo |
| ----------- | ------ |
| Un elemento en cada línea, dentro de los paréntesis | Una función con muchos argumentos o una lista larga |
| Una variable con un buen nombre | Un cálculo con varios pasos |
| Varios textos juntos dentro de paréntesis | Un mensaje largo |

## 📝 Instrucciones:

1. Encuentra las líneas que tienen más de 88 caracteres:

   ```bash
   ruff check exercises/003-long-lines/app.py --select E501
   ```

2. Divídelas. Usa cada una de las tres herramientas al menos una vez.

3. No uses el símbolo `\` al final de una línea. Dentro de paréntesis, Python no lo necesita.

## 📎 Resultado esperado:

```text
Total: 21.6
Hello, Teo. Your order is ready: 6 loaves. You can pick it up until 20:00, at the counter of the shop.
```

## 💡 Pistas:

+ Python une dos textos que están uno al lado del otro: `("Good " "morning")` es `"Good morning"`. Cuidado con el espacio entre ellos.

+ En el cálculo, ¿qué parte le explicarías primero a Bruno? Ese es el nombre de tu variable.
