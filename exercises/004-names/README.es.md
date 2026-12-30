# `004` Nombres

Bruno sabe que `OrderLine` es una clase y que `total_price` es una variable o una función sin abrirlas. La forma en que se escribe un nombre ya se lo dice.

| Qué | Cómo se escribe | Ejemplo |
| --- | --------------- | ------- |
| Clase | `PascalCase` | `OrderLine` |
| Función, variable, parámetro y método | `snake_case` | `total_price` |
| Constante | `UPPER_CASE` | `MAX_LOAVES` |

## 📝 Instrucciones:

1. Mira los nombres que señala ruff:

   ```bash
   ruff check exercises/004-names/app.py --select N
   ```

2. Cámbialos con las mismas palabras y la forma correcta. Por ejemplo, `ShopName` es `shop_name`. Cámbialos **en todos los sitios donde se usan**.

3. El diccionario `row` viene de un archivo, y sus claves son parte de ese archivo. **No cambies las claves**, aunque no te gusten.

## 📎 Resultado esperado:

```text
Rye: 3 x 2.6 = 7.8
```

## 💡 Pistas:

+ En VS Code y Cursor, pon el cursor en un nombre y pulsa `F2`. El editor lo cambia en todos los sitios.

+ Una clave como `"unitPrice"` es un texto, no un nombre. Por eso ruff no dice nada de ella.
