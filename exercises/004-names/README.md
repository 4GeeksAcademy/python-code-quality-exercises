# `004` Names

Bruno knows that `OrderLine` is a class and that `total_price` is a variable or a function without opening them. The way in which a name is written already tells him.

| What | How it's written | Example |
| ---- | ---------------- | ------- |
| Class | `PascalCase` | `OrderLine` |
| Function, variable, parameter and method | `snake_case` | `total_price` |
| Constant | `UPPER_CASE` | `MAX_LOAVES` |

## 📝 Instructions:

1. Look at the names that ruff points out:

   ```bash
   ruff check exercises/004-names/app.py --select N
   ```

2. Rename them with the same words and the right form. For example, `ShopName` is `shop_name`. Change them **in all the places where they are used**.

3. The dictionary `row` comes from a file, and its keys are part of that file. **Don't change the keys**, even if you don't like them.

## 📎 Expected result:

```text
Rye: 3 x 2.6 = 7.8
```

## 💡 Hints:

+ In VS Code and Cursor, put the cursor on a name and press `F2`. The editor changes it in all the places.

+ A key such as `"unitPrice"` is a text, not a name. That's why ruff doesn't say anything about it.
