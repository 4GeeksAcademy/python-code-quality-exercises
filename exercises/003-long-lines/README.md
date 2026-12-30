# `003` Long Lines

A line of 130 characters forces Bruno to move from one side to the other. But cutting it anywhere doesn't help him either. **The aim is that it's easier to read, not only shorter.**

You have three tools:

| Tool | When |
| ---- | ---- |
| One element in each line, inside the parentheses | A function with many arguments, or a long list |
| A variable with a good name | A calculation with several steps |
| Several texts together inside parentheses | A long message |

## 📝 Instructions:

1. Find the lines that have more than 88 characters:

   ```bash
   ruff check exercises/003-long-lines/app.py --select E501
   ```

2. Split them. Use each one of the three tools at least once.

3. Don't use the symbol `\` at the end of a line. Inside parentheses, Python doesn't need it.

## 📎 Expected result:

```text
Total: 21.6
Hello, Teo. Your order is ready: 6 loaves. You can pick it up until 20:00, at the counter of the shop.
```

## 💡 Hints:

+ Python joins two texts that are next to each other: `("Good " "morning")` is `"Good morning"`. Be careful with the space between them.

+ In the calculation, which part would you explain to Bruno first? That's the name of your variable.
