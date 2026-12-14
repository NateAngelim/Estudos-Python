# Estudos-Python
# Python — Day 1: Variables, Typecasting & User Input

First study session focused on Python fundamentals using **PyCharm**, starting the multi-language exploration track (Python, Java, and C#).

## Topics Covered

- **Variables:** Naming conventions, assignment, and working with core data types (`str`, `int`, `float`, `bool`).
- **Typecasting:** Explicit type conversion (such as `int()`, `float()`, and `str()`) and why conversions matter before arithmetic or string formatting.
- **User Input:** Reading values from the console with `input()` and handling the fact that `input()` returns a string by default.

## Practice & Exercises

- Implemented small practice scripts combining console input, type conversion, and basic operations/validations.
- Checked edge cases such as invalid numeric conversions or formatting outputs clearly.

## Key Takeaways

- Always verify the data type coming from `input()` before performing math or comparisons.
- Writing small, standalone scripts in PyCharm makes it easier to test behavior and spot type mismatches early.

## Next Steps

- Continue practicing control flow, operators, and small problem-solving exercises in Python before moving forward in the roadmap.


# Python — Day 2: User Input Practice, Arithmetic, `math` Module & Intro to `if` Statements

Study session focused on reinforcing user input through a Mad Libs game, working with arithmetic operators and the `math` module, and starting conditional logic with `if` statements.

## Topics Covered

- **User Input & Typecasting:** Applying `input()` to build interactive text output and converting numeric values (`float` / `int`) for calculations.
- **Arithmetic Operators & Precedence:** Practicing core arithmetic operations, exponentiation (`**`), and parentheses to keep expression order clear.
- **`math` Module & Math Functions:** Using `math.pi`, `math.e`, `math.sqrt()`, `math.ceil()`, and `math.floor()` to solve geometry and rounding problems.
- **Conditional Statements (`if` / `elif` / `else`):** Starting control flow with comparison operators (`==`, `!=`, `<`, `<=`, `>`, `>=`), logical connectors (`and`, `or`, `not`), and block indentation.

## Practice & Exercises

- Built a **Mad Libs** script to practice `input()` and string formatting.
- Calculated **circle circumference** ($C = 2\pi r$) and **circle area** ($A = \pi r^2$) using `math.pi`.
- Started the **right triangle hypotenuse** exercise using the Pythagorean theorem ($c = \sqrt{a^2 + b^2}$) and `math.sqrt()`, queued to revisit later in the week.

## Key Takeaways

- Moving from basic arithmetic into `math.pi` and `math.sqrt()` makes calculations feel more practical and closer to real problems.
- Introducing `if` statements right after math exercises sets up input validation (such as rejecting non-positive values) and decision-making logic.

## Next Steps

- Revisit and complete the right triangle hypotenuse exercise using `math.sqrt()`.
- Practice `if` / `elif` / `else` exercises and add input validation checks to earlier math scripts.

- # Python — Day 3: Conditionals Practice, Logical Operators, Conditional Expressions & String Methods

Study session focused on consolidating `if`/`elif`/`else` logic through hands-on conversion and validation exercises, introducing logical operators (`and`, `or`, `not`), conditional expressions, and core string methods.

## Topics Covered

- **Conditional Control Flow (`if` / `elif` / `else` & `pass`):** Structuring multi-branch decision blocks, using `pass` as a placeholder while outlining control flow, and ordering validation rules properly.
- **Logical Operators (`and`, `or`, `not`):** Combining and inverting boolean conditions for compound checks.
- **Conditional Expressions (Ternary Operator):** Writing compact single-line `value_if_true if condition else value_if_false` expressions for simple assignments.
- **String Methods & Built-in Helpers:** Working with `len()`, `.find()`, `.isalpha()`, `.upper()`, `.lower()`, `.strip()`, and `.replace()` to inspect and standardize text input.

## Practice & Exercises

- **Arithmetic Calculator:** Built an interactive calculator supporting `+`, `-`, `*`, and `/` with `if`/`elif`/`else`, using `round(..., 3)` to keep division output readable.
- **Weight Converter:** Created a unit converter between kilograms (`kg`) and pounds (`lb`) using conversion factors and `round(..., 1)`.
- **Temperature Converter (Expanded):** Built a temperature converter supporting Celsius (`C`), Fahrenheit (`F`), and extended the base exercise to include Kelvin (`K`), using Celsius as an intermediate conversion step.
- **Username Input Validator:** Implemented input validation checks enforcing a 12-character maximum (`len()`), no spaces (`.find(" ") == -1`), and alphabetic-only characters (`.isalpha()`).

## Key Takeaways

- Using `pass` to draft the full `if`/`elif`/`else` skeleton before filling in formulas keeps multi-branch logic organized and easier to debug.
- Expanding exercises beyond the prompt (such as adding Kelvin to the temperature converter) reinforces formula reuse and exposes edge cases early.
- String methods like `.find()`, `.isalpha()`, `.strip()`, and `.lower()` form the foundation for cleaning and validating raw text data.

## Next Steps

- Revisit and complete the right triangle hypotenuse exercise using the Pythagorean theorem and `math.sqrt()`.
- Continue practicing string indexing/slicing, format specifiers, and loops.
