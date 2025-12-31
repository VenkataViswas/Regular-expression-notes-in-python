# Regular-expression-notes-in-python
---

## 🔹 What is a Regular Expression?

A **Regular Expression (regex)** is a sequence of characters that defines a **search pattern**.
In Python, regex is used for **pattern matching, searching, and text manipulation**.

Python provides the **`re` module** for regex operations.

```python
import re
```

---

## 🔹 Common Regex Functions in Python

| Function        | Description                                |
| --------------- | ------------------------------------------ |
| `re.match()`    | Matches pattern at the **start** of string |
| `re.search()`   | Searches pattern **anywhere** in string    |
| `re.findall()`  | Returns **all matches** as a list          |
| `re.finditer()` | Returns match objects (iterator)           |
| `re.sub()`      | Replaces matched pattern                   |
| `re.split()`    | Splits string using regex                  |

---

### ✅ Example

```python
import re

text = "Python is powerful"
result = re.search("powerful", text)
print(result.group())
```

---

## 🔹 Basic Regex Metacharacters

| Symbol  | Meaning               |             |
| ------- | --------------------- | ----------- |
| `.`     | Any single character  |             |
| `^`     | Start of string       |             |
| `$`     | End of string         |             |
| `*`     | 0 or more repetitions |             |
| `+`     | 1 or more repetitions |             |
| `?`     | 0 or 1 repetition     |             |
| `{n}`   | Exactly n times       |             |
| `{n,m}` | Between n and m times |             |
| `       | `                     | OR operator |

---

### ✅ Example

```python
re.search("^Hello", "Hello World")  # Match at start
re.search("World$", "Hello World")  # Match at end
```

---

## 🔹 Character Classes

| Pattern  | Matches               |
| -------- | --------------------- |
| `[abc]`  | a or b or c           |
| `[a-z]`  | lowercase letters     |
| `[A-Z]`  | uppercase letters     |
| `[0-9]`  | digits                |
| `[^a-z]` | NOT lowercase letters |

---

### ✅ Example

```python
re.findall("[0-9]", "ID123")   # ['1', '2', '3']
```

---

## 🔹 Predefined Character Sets

| Pattern | Meaning            |
| ------- | ------------------ |
| `\d`    | Digit (0–9)        |
| `\D`    | Non-digit          |
| `\w`    | Alphanumeric + `_` |
| `\W`    | Non-alphanumeric   |
| `\s`    | Whitespace         |
| `\S`    | Non-whitespace     |

---

### ✅ Example

```python
re.findall("\d+", "Order 5678")  # ['5678']
```

---

## 🔹 Grouping and Capturing

| Syntax  | Use                 |
| ------- | ------------------- |
| `( )`   | Capture group       |
| `(?: )` | Non-capturing group |

---

### ✅ Example

```python
pattern = r"(\d{2})-(\d{2})-(\d{4})"
match = re.search(pattern, "Date: 15-08-2025")
print(match.groups())
```

---

## 🔹 Quantifiers Summary

| Quantifier | Meaning   |
| ---------- | --------- |
| `*`        | 0 or more |
| `+`        | 1 or more |
| `?`        | 0 or 1    |
| `{n}`      | Exactly n |
| `{n,}`     | n or more |
| `{n,m}`    | n to m    |

---

## 🔹 Flags in Regex

| Flag   | Description         |
| ------ | ------------------- |
| `re.I` | Ignore case         |
| `re.M` | Multiline           |
| `re.S` | Dot matches newline |
| `re.X` | Verbose mode        |

---

### ✅ Example

```python
re.search("python", "Python", re.I)
```

---

## 🔹 Substitution (`re.sub()`)

```python
text = "My number is 9876543210"
new_text = re.sub("\d", "*", text)
print(new_text)
```

---

## 🔹 Splitting (`re.split()`)

```python
re.split("\s+", "Split   this   text")
```

---

## 🔹 Email Validation Regex (Very Important)

```python
pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,8}$"
```

---

## 🔹 Phone Number Validation (India)

```python
pattern = r"^[6-9]\d{9}$"
```

---

## 🔹 Difference: `match()` vs `search()`

| match()    | search()      |
| ---------- | ------------- |
| Start only | Anywhere      |
| Faster     | More flexible |



---

## 🔹 One-Line Cheat Sheet

```python
re.findall(pattern, text)
re.search(pattern, text)
re.sub(pattern, replace, text)
```

---

