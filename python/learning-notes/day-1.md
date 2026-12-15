# Day 1 – Python Fundamentals

**Learning Path:** Python Backend Developer
**Day:** 01
**Topic:** Python Fundamentals
**Goal:** Understand the basic building blocks of Python and write simple programs independently.

---

## 1. What is Python?

Python is a high-level, general-purpose programming language known for its simple and readable syntax.

Python is commonly used for:

- Backend development
- Web development
- Artificial Intelligence (AI)
- Machine Learning (ML)
- Data Science
- Automation
- API development

### Why are we learning Python?

Our goal is to become Python backend developers.

We will eventually use:

- Python – Programming language
- FastAPI – Backend framework
- PostgreSQL – Database
- SQLAlchemy – ORM
- Docker – Application containerisation
- Cloud – Application deployment

---

## 2. Compiled vs Interpreted Languages

### Compiled Language

A compiled language translates source code into machine code before execution.

**Examples:** C and C++.

### Interpreted Language

An interpreted language executes code through an interpreter at runtime.

**Examples:** Python and JavaScript (simplified beginner explanation).

### What is an Interpreter?

An interpreter is software that executes a program's instructions.

Example:

```python
print("Hello, World!")
```

The Python interpreter executes this code and displays:

```text
Hello, World!
```

**Remember:** The interpreter helps Python execute your code.

---

## 3. Python Indentation

Indentation means adding spaces at the beginning of a line.

Python uses indentation to identify code blocks.

The standard convention is **4 spaces**.

Example:

```python
if True:
    print("Hello")
```

Here, `print()` is indented because it belongs to the `if` block.

Incorrect example:

```python
if True:
print("Hello")
```

This produces an `IndentationError`.

### Important points

- Use 4 spaces for indentation.
- Maintain consistent indentation.
- Do not randomly add spaces at the beginning of lines.
- Indentation determines code structure in Python.

---

## 4. Variables

A variable is a named container used to store data.

Example:

```python
name = "Gowshik"
age = 23
height = 193.5
```

Here:

- `name` stores a string.
- `age` stores an integer.
- `height` stores a float.

### Displaying Variables

```python
name = "Gowshik"

print(name)
```

Output:

```text
Gowshik
```

### Python Dynamic Typing

Python is dynamically typed.

This means you do not need to explicitly declare a variable's data type.

Example:

```python
value = 100

value = "Hello"

print(value)
```

Output:

```text
Hello
```

Python allows the variable to refer to a value of a different type.

### Variable Naming Rules

1. Variable names can contain letters, numbers and underscores.
2. Variable names cannot start with a number.
3. Variable names cannot contain spaces.
4. Variable names are case-sensitive.
5. Python keywords cannot be used as variable names.

Correct examples:

```python
customer_name = "John"
product_price = 50
total_amount = 100
```

Incorrect examples:

```python
2name = "John"
customer name = "John"
```

### Naming Convention

Python commonly uses `snake_case`.

Example:

```python
customer_name = "John"
total_product_price = 150
```

---

## 5. Python Data Types

A data type identifies the kind of value stored in a variable.

Python has several built-in data types.

### 5.1 Integer – int

An integer is a whole number without a decimal point.

```python
age = 23
quantity = 10
temperature = -5
```

### 5.2 Float – float

A float is a number containing a decimal point.

```python
price = 19.99
height = 193.5
percentage = 74.5
```

### 5.3 String – str

A string is a sequence of characters enclosed in quotation marks.

```python
name = "Gowshik"
country = "United Kingdom"
```

### 5.4 Boolean – bool

A Boolean represents one of two values:

- `True`
- `False`

Example:

```python
is_logged_in = True
is_available = False
```

**Important:** Python Boolean values must start with capital letters.

### 5.5 None – NoneType

`None` represents the absence of a value.

Example:

```python
result = None

print(result)
```

Output:

```text
None
```

### Checking Data Types

Use the `type()` function.

```python
name = "Gowshik"
age = 23
price = 19.99
is_active = True

print(type(name))
print(type(age))
print(type(price))
print(type(is_active))
```

Output:

```text
<class 'str'>
<class 'int'>
<class 'float'>
<class 'bool'>
```

### Data Type Summary

| Data Type  | Meaning        | Example    |
| ---------- | -------------- | ---------- |
| `int`      | Whole number   | `25`       |
| `float`    | Decimal number | `19.99`    |
| `str`      | Text           | `"Python"` |
| `bool`     | True or False  | `True`     |
| `NoneType` | No value       | `None`     |

---

## 6. Type Conversion

Type conversion means changing a value from one data type to another.

Python provides built-in conversion functions.

| Function  | Purpose             |
| --------- | ------------------- |
| `int()`   | Converts to integer |
| `float()` | Converts to float   |
| `str()`   | Converts to string  |
| `bool()`  | Converts to Boolean |

### Integer Conversion

```python
age = "23"

age = int(age)

print(age)
print(type(age))
```

Output:

```text
23
<class 'int'>
```

### Float Conversion

```python
price = "19.99"

price = float(price)

print(price)
```

Output:

```text
19.99
```

### String Conversion

```python
age = 23

age = str(age)

print(type(age))
```

Output:

```text
<class 'str'>
```

### Boolean Conversion

```python
print(bool(1))
print(bool(0))
print(bool(""))
print(bool("Hello"))
```

Output:

```text
True
False
False
True
```

**Important:** In Python, non-empty strings are truthy.

Even this returns `True`:

```python
print(bool("False"))
```

Why?

Because `"False"` is a non-empty string, not the Boolean value `False`.

---

## 7. Input and Output

Python uses `input()` to receive information from users.

Python uses `print()` to display information.

### Taking User Input

```python
name = input("Enter your name: ")

print(name)
```

Example:

```text
Enter your name: Gowshik
Gowshik
```

### Important: input() Always Returns a String

Example:

```python
age = input("Enter your age: ")

print(type(age))
```

Even if the user enters `23`, Python receives it as a string.

Output:

```text
<class 'str'>
```

### Converting User Input

For integer input:

```python
age = int(input("Enter your age: "))
```

For decimal input:

```python
price = float(input("Enter product price: "))
```

### Combining Input and Calculation

```python
price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))

total = price * quantity

print(total)
```

Example:

```text
Enter product price: 10
Enter quantity: 3
30.0
```

---

## 8. F-Strings

F-strings are used to insert variables and expressions directly into strings.

They make output easier to read.

### Basic Example

```python
name = "Gowshik"

print(f"Hello {name}")
```

Output:

```text
Hello Gowshik
```

### Multiple Variables

```python
name = "Gowshik"
age = 23

print(f"My name is {name} and I am {age} years old.")
```

Output:

```text
My name is Gowshik and I am 23 years old.
```

### Expressions Inside F-Strings

```python
a = 10
b = 20

print(f"Total: {a + b}")
```

Output:

```text
Total: 30
```

### Formatting Decimal Numbers

Use `.2f` to display two decimal places.

```python
price = 19.999

print(f"Price: £{price:.2f}")
```

Output:

```text
Price: £20.00
```

### Using Methods Inside F-Strings

```python
name = "gowshik"

print(f"Customer: {name.title()}")
```

Output:

```text
Customer: Gowshik
```

**Remember:** An f-string starts with `f` before the opening quotation mark. Variables and expressions go inside `{}`.

---

## 9. Python Operators

Operators perform calculations, comparisons and logical operations.

### 9.1 Arithmetic Operators

Arithmetic operators perform mathematical calculations.

| Operator | Meaning             | Example   | Result |
| -------- | ------------------- | --------- | ------ |
| `+`      | Addition            | `10 + 5`  | `15`   |
| `-`      | Subtraction         | `10 - 5`  | `5`    |
| `*`      | Multiplication      | `10 * 5`  | `50`   |
| `/`      | Division            | `10 / 5`  | `2.0`  |
| `%`      | Modulus (remainder) | `10 % 3`  | `1`    |
| `//`     | Floor division      | `10 // 3` | `3`    |
| `**`     | Exponentiation      | `2 ** 3`  | `8`    |

Example:

```python
price = 20
quantity = 3

total = price * quantity

print(total)
```

Output:

```text
60
```

### 9.2 Comparison Operators

Comparison operators compare two values.

They return either `True` or `False`.

| Operator | Meaning                  |
| -------- | ------------------------ |
| `==`     | Equal to                 |
| `!=`     | Not equal to             |
| `>`      | Greater than             |
| `<`      | Less than                |
| `>=`     | Greater than or equal to |
| `<=`     | Less than or equal to    |

Example:

```python
age = 23

print(age > 18)
print(age == 23)
print(age < 18)
```

Output:

```text
True
True
False
```

**Important difference:**

- `=` assigns a value.
- `==` compares two values.

### 9.3 Logical Operators

Logical operators combine or reverse Boolean conditions.

| Operator | Meaning                             |
| -------- | ----------------------------------- |
| `and`    | Both conditions must be True        |
| `or`     | At least one condition must be True |
| `not`    | Reverses a Boolean value            |

Example:

```python
age = 23
has_ticket = True

print(age >= 18 and has_ticket)
```

Output:

```text
True
```

Another example:

```python
is_logged_in = False

print(not is_logged_in)
```

Output:

```text
True
```

### 9.4 Assignment Operators

Assignment operators assign or update variable values.

| Operator | Example   | Equivalent   |
| -------- | --------- | ------------ |
| `=`      | `x = 10`  | Assign 10    |
| `+=`     | `x += 5`  | `x = x + 5`  |
| `-=`     | `x -= 5`  | `x = x - 5`  |
| `*=`     | `x *= 5`  | `x = x * 5`  |
| `/=`     | `x /= 5`  | `x = x / 5`  |
| `//=`    | `x //= 5` | `x = x // 5` |
| `%=`     | `x %= 5`  | `x = x % 5`  |
| `**=`    | `x **= 2` | `x = x ** 2` |

Example:

```python
balance = 100

balance += 50

print(balance)
```

Output:

```text
150
```

---

## 10. Python String Methods

String methods are built-in operations used to manipulate text.

Example:

```python
name = "gowshik"
```

### Common String Methods

| Method          | Purpose                                   | Example                      |
| --------------- | ----------------------------------------- | ---------------------------- |
| `.upper()`      | Converts to uppercase                     | `"hello".upper()`            |
| `.lower()`      | Converts to lowercase                     | `"HELLO".lower()`            |
| `.capitalize()` | Capitalises first character               | `"hello world".capitalize()` |
| `.title()`      | Capitalises each word                     | `"hello world".title()`      |
| `.strip()`      | Removes leading/trailing whitespace       | `" hello ".strip()`          |
| `.replace()`    | Replaces text                             | `"hello".replace("h", "H")`  |
| `.split()`      | Splits a string into parts                | `"a,b".split(",")`           |
| `.find()`       | Finds a substring position                | `"python".find("t")`         |
| `.startswith()` | Checks the beginning                      | `"python".startswith("py")`  |
| `.endswith()`   | Checks the ending                         | `"python".endswith("on")`    |
| `.isdigit()`    | Checks whether all characters are digits  | `"123".isdigit()`            |
| `.isalpha()`    | Checks whether all characters are letters | `"Hello".isalpha()`          |

### Example 1: upper()

```python
name = "gowshik"

print(name.upper())
```

Output:

```text
GOWSHIK
```

### Example 2: lower()

```python
email = "GOWSHIK@GMAIL.COM"

print(email.lower())
```

Output:

```text
gowshik@gmail.com
```

### Example 3: title()

```python
product_name = "wireless headphones"

print(product_name.title())
```

Output:

```text
Wireless Headphones
```

### Example 4: strip()

```python
name = "   Gowshik   "

print(name.strip())
```

Output:

```text
Gowshik
```

### Example 5: replace()

```python
message = "I love Java"

print(message.replace("Java", "Python"))
```

Output:

```text
I love Python
```

### Example 6: split()

```python
skills = "Python,SQL,FastAPI"

print(skills.split(","))
```

Output:

```text
['Python', 'SQL', 'FastAPI']
```

### Example 7: startswith()

```python
website = "https://google.com"

print(website.startswith("https"))
```

Output:

```text
True
```

### Example 8: endswith()

```python
email = "gowshik@gmail.com"

print(email.endswith("@gmail.com"))
```

Output:

```text
True
```

### Important: Strings Are Immutable

Strings are immutable, which means their original contents cannot be changed directly.

Example:

```python
name = "gowshik"

name.upper()

print(name)
```

Output:

```text
gowshik
```

The `.upper()` method returns a new string. It does not automatically modify the original variable.

To store the result:

```python
name = "gowshik"

name = name.upper()

print(name)
```

Output:

```text
GOWSHIK
```

---

## 11. Boolean Input Without If/Else

Sometimes we need to ask users a Yes/No or True/False question.

We can convert text input into a Boolean value using comparison.

Example:

```python
is_premium = input("Are you a premium member? ").strip().lower() == "true"

print(is_premium)
```

If the user enters:

```text
true
```

Output:

```text
True
```

If the user enters:

```text
false
```

Output:

```text
False
```

### Boolean Multiplication

Python treats Boolean values as numbers in arithmetic operations:

- `True` behaves like `1`.
- `False` behaves like `0`.

Example:

```python
discount = True * 10

print(discount)
```

Output:

```text
10
```

Another example:

```python
discount = False * 10

print(discount)
```

Output:

```text
0
```

This technique can be useful when calculating conditional values without using `if/else`.

---

