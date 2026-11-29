print("""
============================================================
                    PYTHON STUDY NOTES
============================================================
""")

print("""
------------------------------------------------------------
1. VARIABLES AND DATA TYPES
------------------------------------------------------------

A variable is a name used to store or refer to a value. You can use that name later in your program.

A data type tells you what kind of value a variable holds. For example, 16 is an integer, while "Alison" is a string.

Python has several built-in data types. The ones covered here are grouped below.
""")

print("""
============================================================
A. NUMERIC TYPES
============================================================

There are THREE numeric data types: int, float and complex.

1. INTEGERS (int)
   Integers are whole numbers without a decimal point.
   They can be positive, negative or zero.

   Examples:
   age = 16
   games_played = 10
   temperature_change = -3

   print(f"Age: {age}")
   print(f"Games played: {games_played}")
   print(f"Temperature change: {temperature_change}")
   print("Data type of age:", type(age))

   Output:
   Age: 16
   Games played: 10
   Temperature change: -3
   Data type of age: <class 'int'>


2. FLOATS (float)
   Floats are numbers that contain a decimal point.
   They are commonly used for measurements, prices and values that can have a fractional part.

   Examples:

   price = 10.99
   temperature = 25.5
   average_score = 82.75

   print(f"Item price: ${price}")
   print(f"Temperature: {temperature}°C")
   print(f"Average score: {average_score}")
   print("Data type of price:", type(price))

   Output:

   Item price: $10.99
   Temperature: 25.5°C
   Average score: 82.75
   Data type of price: <class 'float'>


3. COMPLEX NUMBERS (complex)
   A complex number has two parts:
   - Real part: the ordinary number.
   - Imaginary part: the number multiplied by the imaginary
     unit, which Python represents using the letter j.

   Examples:

   number_a = 5 + 3j
   number_b = 2 - 4j

   print("First complex number:", number_a)
   print("Second complex number:", number_b)
   print("Real part:", number_a.real)
   print("Imaginary part:", number_a.imag)
   print("Sum:", number_a + number_b)
   print("Data type:", type(number_a))

   Output:

   First complex number: (5+3j)
   Second complex number: (2-4j)
   Real part: 5.0
   Imaginary part: 3.0
   Sum: (7-1j)
   Data type: <class 'complex'>

     
   
   IMPORTANT:
   Python uses j instead of i to represent the imaginary unit.
""")

print("""
============================================================
B. TEXT TYPE
============================================================


4. STRINGS (str)
   A string is a sequence of characters enclosed in single quotes (' ') or double quotes (" "). Strings are mainly used to represent text.

   A string can contain letters, numbers, spaces and symbols.

   Examples:

   first_name = "Alison"
   email = "alisonc234.com"
   message = "Python is interesting!"

   print(f"Hello, {first_name}.")
   print(f"Your email is {email}.")
   print(f"Message: {message}")
   print("Data type of first_name:", type(first_name))

   Output:

   Hello, Alison.
   Your email is alisonc234.com.
   Message: Python is interesting!
   Data type of first_name: <class 'str'>

   IMPORTANT:
   A string can contain digits, but that does not make it a number. For example, "16" is a string, while 16 is an integer. Convert a numeric string before doing arithmetic
   with it.
""")

print("""
============================================================
C. BOOLEAN TYPE
============================================================

5. BOOLEANS (bool)
   A Boolean has only two possible values: True or False.
   Python uses Booleans when checking conditions and making decisions.

   Examples:

    is_student = True
    for_sale = False
    is_online = True

    if is_student:
        print("You are a student.")
    else:
        print("You are not a student.")

    if for_sale:
        print("The item is for sale.")
    else:
        print("The item is not for sale.")

    if is_online:
        print("You are online.")
    else:
        print("You are not online.")

    print("Data type of is_student:", type(is_student))

    Output:
    You are a student.
    The item is not for sale.
    You are online.
    Data type of is_student: <class 'bool'>
    """)

print("""
============================================================
D. SEQUENCE TYPES
============================================================

A sequence stores multiple items in a particular order.
Python has three built-in sequence types commonly grouped here: list, tuple and range.

6. LISTS (list)
   A list stores multiple items in one variable. Lists are ordered, allow duplicate values and can be changed after they are created. This ability to be changed is called
   MUTABILITY.

   Lists use square brackets [ ].

   Example:

   student_names = ["Alison", "David", "Mariam", "David"]

   print("Students:", student_names)
   print("First student:", student_names[0])
   print("Number of students:", len(student_names))
   student_names[1] = "Daniel"
   print("After changing the second name:", student_names)
   print("Data type:", type(student_names))

   Output:
   Students: ['Alison', 'David', 'Mariam', 'David']
   First student: Alison
   Number of students: 4
   After changing the second name: ['Alison', 'Daniel', 'Mariam', 'David']
   Data type: <class 'list'>

   
   IMPORTANT:
   Python starts counting positions at 0, not 1.
   Therefore, student_names[0] accesses the first item.
   Lists can be edited, and they can contain different data types, although related items are often grouped together.

7. TUPLES (tuple)
   A tuple also stores multiple items in an ordered sequence.
   Unlike a list, a tuple cannot be changed after it is created. This is called IMMUTABILITY.

   Tuples use parentheses ( ).

   Example:

   screen_resolution = (1920, 1080)

   print("Screen resolution:", screen_resolution)
   print("Width:", screen_resolution[0])
   print("Height:", screen_resolution[1])
   print("Data type:", type(screen_resolution))

   Output:
   Screen resolution: (1920, 1080)
   Width: 1920
   Height: 1080
   Data type: <class 'tuple'>

   
   IMPORTANT:
   A tuple is useful when a group of values should stay unchanged, such as a fixed screen resolution or a set of coordinates.

8. RANGES (range)
   A range represents a sequence of whole numbers.
   It is commonly used when you need a sequence of numbers, especially when repeating actions with loops.

   Example:

   number_sequence = range(1, 6)

   print("Range object:", number_sequence)
   print("Numbers in the range:", list(number_sequence))
   print("Data type:", type(number_sequence))

   Output:
   Range object: range(1, 6)
   Numbers in the range: [1, 2, 3, 4, 5]
   Data type: <class 'range'>

   
   The range(1, 6) example represents 1, 2, 3, 4 and 5.
   The ending number (6) is NOT included.

   IMPORTANT:
   range() does not normally store every number as a list.
   It represents the sequence efficiently. You can convert it to a list with list() when you want to display all its values together.
""")

print("""
============================================================
E. MAPPING TYPE
============================================================

9. DICTIONARIES (dict)
   A dictionary stores information in KEY-VALUE pairs.
   Each key is used to access its corresponding value.

   Dictionaries use curly brackets { } with a colon between each key and its value.

   Example:

    student = {
        "name": "Alison",
        "age": 16,
        "is_student": True
   }

   print("Student details:", student)
   print("Student name:", student["name"])
   print("Student age:", student["age"])
   student["age"] = 17
   print("Age after updating:", student["age"])
   print("Data type:", type(student))

   Output:
   Student details: {'name': 'Alison', 'age': 16, 'is_student': True}
   Student name: Alison
   Student age: 16
   Age after updating: 17
   Data type: <class 'dict'>

   
   IMPORTANT:
   - Dictionary keys must be unique.
   - Values can be changed, added or removed.
   - A dictionary is useful when each piece of information
     has a label, such as a student's name, age and score.
""")

print("""
============================================================
F. SET TYPES
============================================================

10. SETS (set)
    A set stores unique items. It does not keep items in a fixed positional order, and it automatically removes duplicate values.

    Sets use curly brackets { }.

    Example:

   colours = {"red", "blue", "green", "red"}

   print("Colours:", colours)
   print("Number of unique colours:", len(colours))
   colours.add("yellow")
   print("After adding yellow:", colours)
   print("Data type:", type(colours))

   Output (the order may differ):
   Colours: {'red', 'blue', 'green'}
   Number of unique colours: 3
   After adding yellow: {'red', 'blue', 'green', 'yellow'}
   Data type: <class 'set'>

   
   IMPORTANT:
   The order in which a set displays its items is not guaranteed. Do not use positions such as colours[0] to access a set item.

   To create an empty set, use set(), NOT {}.
   Empty curly brackets {} create an empty dictionary.

11. FROZEN SETS (frozenset)
   A frozenset is similar to a set because it stores unique items. However, a frozenset cannot be changed after it has been created. It is an immutable set.

   Example:

   fixed_permissions = frozenset(["read", "write", "share"])

   print("Permissions:", fixed_permissions)
   print("Contains read:", "read" in fixed_permissions)
   print("Data type:", type(fixed_permissions))

   Output (the order may differ):
   Permissions: frozenset({'read', 'write', 'share'})
   Contains read: True
   Data type: <class 'frozenset'>

   
   IMPORTANT:
   Unlike a normal set, you cannot add or remove items from a frozenset after creating it.
""")

print("""
============================================================
G. BINARY TYPES
============================================================

Binary data is data represented as bytes. It is commonly used when working with files, images, audio, networking and other data that is not ordinary text.

12. BYTES (bytes)
    bytes stores a sequence of byte values. A bytes object cannot be changed after it is created, so it is immutable.

    A bytes literal usually begins with b before the quotes.

    Example:

    image_data = b"ABC"

    print("Bytes value:", image_data)
    print("First byte:", image_data[0])
    print("Data type:", type(image_data))

    Output:
    Bytes value: b'ABC'
    First byte: 65
    Data type: <class 'bytes'>


   IMPORTANT:
   Each item in bytes is a number from 0 to 255.
   For example, the first byte in b"ABC" is 65, which is the numeric code for the letter A in ASCII.

13. BYTEARRAY (bytearray)
    bytearray is similar to bytes, but it can be changed after it is created. In other words, it is mutable.

    Example:

    editable_data = bytearray(b"hello")

    print("Before changing:", editable_data)
    editable_data[0] = 72
    print("After changing:", editable_data)
    print("Data type:", type(editable_data))

    Output:
    Before changing: bytearray(b'hello')
    After changing: bytearray(b'Hello')
    Data type: <class 'bytearray'>
   
    NOTE: The number 72 represents the letter H in ASCII, so the first letter changes from h to H.

14. MEMORYVIEW (memoryview)
    A memoryview gives you a view of data stored in another bytes-like object. It lets you access or work with the original data without making another full copy.

    Example:

    original_data = bytearray(b"hello")
    data_view = memoryview(original_data)

    print("Original data:", original_data)
    print("First byte through memoryview:", data_view[0])
    data_view[0] = 72
    print("Original data after editing through the view:", original_data)
    print("Data type:", type(data_view))

    Output:
    Original data: bytearray(b'hello')
    First byte through memoryview: 104
    Original data after editing through the view: bytearray(b'Hello')
    Data type: <class 'memoryview'>

   
    IMPORTANT:
    A memoryview is more advanced than the other types in this section. For now, understand that it provides access to the data of another object rather than being a normal text string or a separate list of values.
""")

print("""
============================================================
H. NONE TYPE
============================================================

15. NONE (NoneType)
    None represents the absence of a value. It is different
    from 0, False and an empty string ("").

    Example:

    book = None

    print("Value of book:", book)
    print("Data type of book:", type(book))

    Output:
    Value of book: None
    Data type of book: <class 'NoneType'>

   
    None is useful when a variable has not been given a meaningful value yet, or when a function has no result to return.

    """)

print("""
============================================================
SUMMARY: THE 15 BUILT-IN DATA TYPES
============================================================

NUMERIC DATA TYPES:
   1. int
   2. float
   3. complex

TEXT DATA TYPE:
   4. str

BOOLEAN DATA TYPE:
   5. bool

SEQUENCE DATA TYPES:
   6. list
   7. tuple
   8. range

MAPPING DATA TYPES:
   9. dict

SET DATA TYPES:
   10. set
   11. frozenset

BINARY DATA TYPES:
   12. bytes
   13. bytearray
   14. memoryview

NONE DATA TYPE:
   15. NoneType

IMPORTANT:
   These are 15 commonly listed built-in data types grouped into categories. Python also has other built-in types and allows programmers to create their own types using classes.

   A useful distinction:
   - Mutable means an object can be changed after creation.
   - Immutable means an object cannot be changed after creation.

   Examples:
   Mutable: list, dict, set and bytearray.
   Immutable: int, float, complex, str, tuple, range, frozenset, bytes and NoneType.

   Python is case-sensitive. For example, age, Age and AGE are three different variable names.

   Variable names should be descriptive. Use names such as student_score rather than unclear names such as x, when the meaning matters. Names cannot begin with a number.

""")

print("""
------------------------------------------------------------
2. TYPECASTING
------------------------------------------------------------

Typecasting is the process of converting a value from one data type to another.

Common conversion functions:
   int()   - converts a compatible value to an integer
   float() - converts a compatible value to a float
   str()   - converts a value to a string
   bool()  - converts a value to a Boolean

Example:

name = "Alison"
age = 16
gpa = 3.5
is_student = True

print("   Type of name:", type(name))
print("   Type of age:", type(age))
print("   Type of gpa:", type(gpa))
print("   Type of is_student:", type(is_student))


Output
   Type of name: <class 'str'>
   Type of age: <class 'int'>
   Type of gpa: <class 'float'>
   Type of is_student: <class 'bool'>

Example:
age = float(age)
name_as_boolean = bool(name)

print("  After converting age to float:")
print("  Value:", age)
print("  Type:", type(age))

Output:
   After converting age to float:
   Value: 16.0
   Type: <class 'float'>

Example:

print("  After converting a non-empty name to bool:")
print("  Value:", name_as_boolean)
print("  Type:", type(name_as_boolean))

Output:

   After converting a non-empty name to bool:
   Value: True
   Type: <class 'bool'>


IMPORTANT:
   - bool("Alison") is True because the string is not empty.
   - bool("") is False because the string is empty.
   - bool(0) is False, while bool(1) is True.
   - int(4.9) becomes 4; it removes the decimal part rather
     than rounding to the nearest whole number.

Be careful: not every conversion is valid. For example,
int("hello") causes a ValueError because "hello" is not
a valid integer.

""")

print("""
------------------------------------------------------------
3. USER INPUT
------------------------------------------------------------

input() displays a prompt and waits for the user to enter
something. It returns the entered value as a string.

Example code:
   location = input("Where are you? ")
   name = input("What is your name? ")
   print(f"Good day, {name}. Welcome to {location}!")

F-STRINGS:
   An f-string allows you to place variables or expressions inside a string by putting f before the opening quote.
   Write the variable or expression inside curly brackets.

Example:
   name = "Alison"
   print(f"Hello, {name}!")

IMPORTANT:
   input() always returns a string, even when the user
   enters digits. Convert the input when you need to use it as a number.

Example code:
   years = input("Enter your age: ")
   print(type(years))       # str

   years = int(years)
   print(type(years))       # int
   print(years + 2)

The last line adds 2 to the age because years is now an integer. If you tried to add 2 before converting it, Python would raise a TypeError.

""")

print("""
------------------------------------------------------------
4. ARITHMETIC AND ASSIGNMENT OPERATORS
------------------------------------------------------------

ARITHMETIC OPERATORS

Operator    Meaning                  Example
   +        Addition                 5 + 2 = 7
   -        Subtraction              5 - 2 = 3
   *        Multiplication           5 * 2 = 10
   /        Division                 5 / 2 = 2.5
   //       Floor division           5 // 2 = 2
   **       Exponentiation           5 ** 2 = 25
   %        Modulo (remainder)       5 % 2 = 1

MODULO (%):
   Modulo gives the remainder after division.

   Example:
   remainder = 14 % 3
   print(remainder)

   Output:
   2

   Modulo can also help check whether a number is even or odd:
   - If number % 2 == 0, the number is even.
   - Otherwise, the number is odd.

ASSIGNMENT OPERATORS

1. Standard assignment (=)
   The = operator assigns a value to a variable.

   Example:
   friend = 12
   friend = friend + 2
   print(friend)

   Output:
   14

2. Augmented assignment (+=, -=, *=, /=, etc.)
   Augmented assignment combines an operation with assignment.

   Example:
   friend = 12
   friend += 1
   print(friend)

   Output:
   13

   friend += 1 is a shorter way of writing friend = friend + 1.

IMPORTANT:
   = assigns a value.
   == compares two values to check whether they are equal.
   They are not interchangeable like " and '.

""")

print("""
------------------------------------------------------------
5. BUILT-IN MATHEMATICAL FUNCTIONS
------------------------------------------------------------

These are built-in Python functions. You can use them without importing the math module.

Let:
   x = 2.8
   y = -5
   z = 5.5

1. round()
   Rounds a number to a chosen number of decimal places.
   If the second argument is omitted, it rounds to 0 places.

   Example:
   print(round(x))
   Output: 3

   Example:
   print(round(3.14159, 2))
   Output: 3.14

2. abs()
   Returns the absolute value: the distance from zero.

   Example:
   print(abs(y))
   Output: 5

3. pow()
   Raises a number to the power of another number.

   Example:
   print(pow(2, 3))
   Output: 8

   This is also possible with the ** operator:
   print(2 ** 3)

4. max()
   Returns the largest value from the supplied values.

   Example:
   print(max(x, y, z))
   Output: 5.5

5. min()
   Returns the smallest value from the supplied values.

   Example:
   print(min(x, y, z))
   Output: -5

NOTE:
   round() does not always behave like the school rule of rounding every .5 upward. Python uses a method called rounding to even for exact halfway cases.

""")

print("""
------------------------------------------------------------
6. IMPORTED MATHEMATICAL FUNCTIONS
------------------------------------------------------------

Python's math module provides additional mathematical constants and functions.

To use it, import the module before using its contents.

Example:
   import math
   print(math.pi)

Output:
   3.141592653589793

IMPORTANT:
   math.pi and math.e are constants, not functions.
   Do not write parentheses after them.

Useful math module members:

   math.pi         - the value of pi
   math.e          - Euler's number
   math.sqrt(x)    - square root of x
   math.ceil(x)    - rounds x upward to an integer
   math.floor(x)   - rounds x downward to an integer
   math.radians(x) - converts degrees to radians
   math.degrees(x) - converts radians to degrees
   math.sin(x)     - sine of x (x is in radians)
   math.cos(x)     - cosine of x (x is in radians)
   math.tan(x)     - tangent of x (x is in radians)

Example code:
   import math

   x = math.cos(math.radians(60))
   print(round(x, 2))

Output:
   0.5

NOTE:
   Trigonometric functions in the math module use radians, not degrees. math.radians() converts degrees to radians.

""")

print("""
------------------------------------------------------------
7. CONDITIONAL STATEMENTS: if, elif AND else
------------------------------------------------------------

An if statement executes a block of code only when its condition is True. If the condition is False, Python skips that block.

BASIC STRUCTURE:

   if condition:
       # code runs when condition is True

   elif another_condition:
       # code runs if the earlier conditions were False
       # and this condition is True

   else:
       # code runs if none of the conditions above is True

The elif and else parts are optional. You can use more than one elif in the same conditional structure.

1. IF STATEMENT ONLY

   height = float(input("Enter your height in metres: "))

   if height >= 2:
       print("You are tall.")

   If the condition is False, nothing is printed by this
   if statement because there is no else branch.

2. IF AND ELSE

   height = float(input("Enter your height in metres: "))

   if height >= 2:
       print("You are tall.")
   else:
       print("You are below 2 metres tall.")

   The else block runs when the if condition is False.

3. IF, ELIF AND ELSE

   height = float(input("Enter your height in metres: "))

   if height >= 5:
       print("That is an extraordinary height!")
   elif height >= 2:
       print("You are tall.")
   elif height == 0:
       print("The height entered is zero.")
   else:
       print("You are below 2 metres tall.")

IMPORTANT: ORDER MATTERS.
   Python checks conditions from top to bottom. Once it finds a True condition, it runs that block and skips the remaining
   elif and else branches.

   Therefore, put more specific or higher-threshold conditions before broader conditions when the broader condition could also be True.

IMPORTANT: COMPARISON OPERATORS

   ==   Equal to
   !=   Not equal to
   >    Greater than
   <    Less than
   >=   Greater than or equal to
   <=   Less than or equal to

   Use == to compare values. A single = is for assignment.

""")

print("""
------------------------------------------------------------
8. LOGICAL OPERATORS
------------------------------------------------------------

Logical operators allow you to combine multiple conditions in a single statement or reverse the result of a condition.

Python has THREE logical operators:
    1. and
    2. or
    3. not


1. THE 'or' OPERATOR

   The 'or' operator allows you to check multiple conditions.
   If AT LEAST ONE condition is True, the entire statement evaluates to True.

   The entire statement is only False when ALL conditions are False.

   Example:

   temp = 10
   sunny = True

   if 26 <= temp <= 50 or sunny:
       print("You can go outside!")
   else:
       print("You can't go outside.")

   Output:
   You can go outside!

   NOTE:
   Even though the temperature is only 10°C, the statement still evaluates to True because sunny is True.

   Python only needs ONE of the conditions to be True.


2. THE 'and' OPERATOR

   The 'and' operator allows you to combine two or more conditions.

   ALL conditions must be True for the entire statement to evaluate to True.

   If even ONE condition is False, the entire statement evaluates to False.

   Example 1:

   temp = 25
   sunny = True

   if temp >= 50 and sunny:
       print("The weather is too hot.")
   else:
       print("You can go outside.")

   Output:
   You can go outside.

   NOTE:
   Although sunny is True, temp >= 50 is False.
   Since BOTH conditions must be True, the entire statement evaluates to False.
   

   Example 2:

   temp = 15
   cold = False

   if temp <= 15 and cold:
       print("The weather is cold.")
   else:
       print("You can go outside.")

   Output:
   You can go outside.

   NOTE:
   temp <= 15 is True, but cold is False.
   Since one condition is False, the entire statement evaluates to False.


3. THE 'not' OPERATOR

   The 'not' operator reverses the Boolean result of a condition.

   If a condition is True, 'not' makes it False.
   If a condition is False, 'not' makes it True.

   Example:

   temp = 15
   cold = False

   if temp <= 15 and not cold:
       print("The weather is cold.")
   else:
       print("You can go outside.")

   Output:
   The weather is cold.

   NOTE:
   cold is False, but 'not cold' reverses it to True.

   Therefore:
       temp <= 15  = True
       cold        = False
       not cold    = True

   The final condition becomes:

       True and True = True

   This is why the first print statement executes.


IMPORTANT: SUMMARY OF LOGICAL OPERATORS

   and:
       True only when ALL conditions are True.

   or:
       True when AT LEAST ONE condition is True.

   not:
       Reverses True to False and False to True.

   NOTE: Python evaluates not before and, and and before or. Use parentheses when you want to make the order of a combined condition clearer.
""")

print("""
------------------------------------------------------------
9. Conditional Expressions
------------------------------------------------------------

A conditional expression is a short way to choose between two values using a condition. It is written on one line and is also called a ternary expression in some programming languages.

SYNTAX:
x if condition else y

Python uses the value before 'if' when the condition is True. If it is False, Python uses the value after 'else'.

1. PRINTING A VALUE USING A CONDITIONAL EXPRESSION

Example:

num = 5

print("Positive" if num > 0 else "Not positive")

Output:
Positive

Explanation:
Python checks if num is greater than 0. Since num is 5, the condition is True, so it prints "Positive".

If num was 0 or -5, the condition would be False, so it would print "Not positive".

2. CHECKING IF A NUMBER IS EVEN OR ODD

We can use the modulus operator (%) to check whether a number is divisible by 2.

Example:

num = 6

result = "Even" if num % 2 == 0 else "Odd"

print(result)

Output:
Even

Explanation:
If a number divided by 2 has a remainder of 0, it is even. Otherwise, it is odd.

In this example, 6 % 2 gives 0, so Python returns "Even".

3. FINDING THE MAXIMUM AND MINIMUM NUMBER

We can use conditional expressions to compare two numbers and return the larger or smaller one.

Example 1: Maximum number

a = 6
b = 7

max_num = a if a > b else b

print(max_num)

Output:
7

Explanation:
If a is greater than b, return a. Otherwise, return b.

Example 2: Minimum number

min_num = a if a < b else b

print(min_num)

Output:
6

Explanation:
If a is less than b, return a. Otherwise, return b.

NOTE:
A conditional expression is useful when you only need to choose between two values based on one condition. However, if you need to check several conditions or execute multiple lines of code, a normal if-elif-else statement is usually more suitable.

============================================================
""")

print("""
------------------------------------------------------------
10. String Methods
------------------------------------------------------------

String methods are operations that let us work with strings. They can search for text, change letter case, check a string's contents or replace part of it.

1. THE len() FUNCTION

The len() function returns the total number of characters in a string, including spaces and special characters.

Example:
name = "Alison"
name_length = len(name)
print(name_length)

Output:
6

NOTE:
len() is a built-in function, not a string method. It can also be used with other data types such as lists and tuples.

2. THE find() METHOD

The find() method searches for a character or group of characters in a string and returns the index (position) of its first occurrence.

Example:
name = "Alison"
position = name.find("i")
print(position)

Output:
2

NOTE:
Python starts counting positions from 0, not 1. If the character or group of characters cannot be found, find() returns -1.

3. THE rfind() METHOD

The rfind() method works like find(), but searches for the last occurrence of a character or group of characters.

Example:
name = "Alison Alison"
position = name.rfind("Alison")
print(position)

Output:
7

Explanation:
The first "Alison" starts at index 0, while the second starts at index 7. rfind() returns the position of the last occurrence.

4. THE capitalize() METHOD

The capitalize() method makes the first character of a string uppercase and converts the remaining letters to lowercase.

Example:
name = "aLISON"
capitalized_name = name.capitalize()
print(capitalized_name)

Output:
Alison

5. THE upper() METHOD

The upper() method converts all alphabetic characters in a string to uppercase.

Example:
name = "Alison"
uppercase_name = name.upper()
print(uppercase_name)

Output:
ALISON

6. THE lower() METHOD

The lower() method converts all alphabetic characters in a string to lowercase.

Example:
name = "ALISON"
lowercase_name = name.lower()
print(lowercase_name)

Output:
alison

7. THE isdigit() METHOD

The isdigit() method checks whether a string contains only digits and returns a Boolean value (True or False).

Example 1:
number = "12345"
print(number.isdigit())

Output:
True

Example 2:
number = "12345A"
print(number.isdigit())

Output:
False

Explanation:
The first string contains only digits, so it returns True. The second contains a letter, so it returns False.

NOTE:
Even though "12345" contains digits, it is still a string because it is enclosed in quotation marks.

8. THE isalpha() METHOD

The isalpha() method checks whether a string contains only alphabetic characters (letters) and returns True or False.

Example 1:
name = "Alison"
print(name.isalpha())

Output:
True

Example 2:
name = "Alison123"
print(name.isalpha())

Output:
False

Example 3:

name = "Alison Chiagoziem"
print(name.isalpha())

Output:
False

NOTE:
isalpha() returns False if the string contains numbers, spaces or punctuation marks. It only accepts alphabetic characters.

9. THE count() METHOD

The count() method returns the number of times a particular character or group of characters appears in a string.

Example:
phone_number = "080-123-4567"
number_of_dashes = phone_number.count("-")
print(number_of_dashes)

Output:
2

Explanation:
There are two dashes in the phone number, so count() returns 2.

10. THE replace() METHOD

The replace() method replaces all occurrences of a specified character or group of characters with another value.

Syntax:
string.replace(old_value, new_value)

Example 1:
phone_number = "080-123-4567"
new_number = phone_number.replace("-", " ")
print(new_number)

Output:
080 123 4567

Example 2:
new_number = phone_number.replace("-", "")
print(new_number)

Output:
0801234567

NOTE:
String methods such as replace() return a new string. They do not directly change the original String because strings are immutable.

11. THE dir() FUNCTION

The dir() function displays a list of the available methods and attributes of an object.

Example:
print(dir(str))

Explanation:
dir(str) displays the available methods and attributes associated with Python's string type.

You can also use dir() with a string variable.

Example:
name = "Alison"
print(dir(name))

12. THE help() FUNCTION

The help() function provides information about an object, including how its methods and attributes work.

Example:
help(str)

Explanation:
help(str) displays information about Python's string type and the methods available to it.

You can also request help for an individual method.

Example:
help(str.find)

IMPORTANT NOTE:
The isalpha() method also rejects punctuation marks and special characters, not just digits and spaces. Therefore, this program is stricter than the three rules listed above.

""")

print("""
------------------------------------------------------------
11. String indexing
------------------------------------------------------------

String indexing lets us access characters in a string by their positions. We use square brackets [] after the variable name; this is called the indexing operator.

Python supports three fields when indexing a string:
1. Starting index
2. Ending index
3. Step

1. ACCESSING INDIVIDUAL CHARACTERS

Every character in a string has an index (position). Python starts counting from 0 instead of 1.

Example:
credit_number = "1234-5678-9012-3456"
print(credit_number[0])
print(credit_number[1])
print(credit_number[2])
print(credit_number[3])

Output:
1
2
3
4

Explanation:
The first character is at index 0, the second is at index 1, and so on.

2. ACCESSING A RANGE OF CHARACTERS (SLICING)

We can access a group of characters by providing a starting index and an ending index, separated by a colon.
Syntax: string[start:end]

Example:
credit_number = "1234-5678-9012-3456"
print(credit_number[0:4])

Output:
1234

Explanation:
Python starts at index 0 and stops before index 4.

IMPORTANT:
The starting index is inclusive, meaning it is included in the result. The ending index is exclusive, meaning it is not included.
You can also omit the starting index if you want to begin from the beginning of the string.

Example:
print(credit_number[:4])

Output:
1234

3. ACCESSING ANOTHER SECTION OF A STRING

We can specify different starting and ending positions to access another section of a string.

Example:
credit_number = "1234-5678-9012-3456"
print(credit_number[5:9])

Output:
5678

Explanation:
Python begins at index 5 and stops before index 9.

4. ACCESSING CHARACTERS FROM A STARTING POSITION TO THE END

If you want to access everything from a particular position to the end of a string, you can omit the ending index.

Example:
credit_number = "1234-5678-9012-3456"
print(credit_number[5:])

Output:
5678-9012-3456

Explanation:
Python starts at index 5 and continues until the end of the string.

5. NEGATIVE INDEXING

Python also allows us to use negative indexes to access characters from the end of a string.
The last character has an index of -1, the second-to-last character has an index of -2, and so on.

Example:

credit_number = "1234-5678-9012-3456"

print(credit_number[-1])
print(credit_number[-2])
print(credit_number[-3])
print(credit_number[-4])

Output:
6
5
4
3

6. USING THE STEP FIELD

The step field determines how many positions Python moves forward when accessing characters in a string.

Syntax: string[start:end:step]

Example 1:
credit_number = "1234-5678-9012-3456"
print(credit_number[::2])

Output:
13-689135

Explanation:
Python starts from the beginning and accesses every second character until the end of the string.

Example 2:
print(credit_number[::3])

Output:
14-7-36

Explanation:
Python accesses every third character.

NOTE:
If you want to specify a step without specifying a starting or ending index, you must use two colons.

7. GETTING THE LAST FOUR CHARACTERS

Negative indexing makes it easy to access characters from the end of a string.

Example:
credit_number = "1234-5678-9012-3456"
last_digits = credit_number[-4:]
print(f"Your credit card number ends with {last_digits}")

Output:
Your credit card number ends with 3456

Explanation:
-4 represents the fourth character from the end. Python starts there and continues to the end of the string.

8. REVERSING A STRING

We can reverse a string by using a negative step of -1.

Example:
credit_number = "1234-5678-9012-3456"
credit_number = credit_number[::-1]
print(credit_number)

Output:
6543-2109-8765-4321

Explanation:
The step of -1 tells Python to move backwards through the string, reversing its characters.

IMPORTANT RULES:
- Indexing starts from 0.
- Negative indexing starts from -1 at the end of the string.
- The starting index is inclusive.
- The ending index is exclusive.
- You can omit the starting or ending index.
- A step determines how many positions to move between characters.
- A step of -1 reverses a string.

============================================================
""")

print("""
------------------------------------------------------------
12. Format Specifiers
------------------------------------------------------------

Format Specifiers allow us to control how values are displayed in a string. They are commonly used inside f-strings.
Within a placeholder, we can insert a colon followed by certain formatting options (flags). These options determine how Python displays the value.

SYNTAX:

f"{variable:specifier}"

1. DECIMAL POINT PRECISION

We can control the number of decimal places displayed when working with floating-point numbers. To do this, we use a dot (.) followed by the number of decimal places and the letter f.

Example:
price = 3.14159

print(f"{price:.2f}")
print(f"{price:.1f}")
print(f"{price:.3f}")

Output:
3.14
3.1
3.142

Explanation:
- .2f displays two decimal places.
- .1f displays one decimal place.
- .3f displays three decimal places.

NOTE:
Python rounds the displayed value to the specified number of decimal places.

2. ALLOCATING SPACE (FIELD WIDTH)

We can specify the total amount of space allocated to display a value by inserting a number after the colon.

Example:

price1 = 3.14
price2 = 987.65
price3 = 12.34

print(f"{price1:10}")
print(f"{price2:10}")
print(f"{price3:10}")

Output:
price1 =       3.14
price2 =     987.65
price3 =      12.34

Explanation:
Each value is allocated a total width of 10 characters. Python uses spaces to fill the remaining positions.

3. ZERO PADDING

We can add zeros before a number to fill the specified field width.

Example:

price1 = 3.14
price2 = 987.65
price3 = 12.34

print(f"{price1:010}")
print(f"{price2:010}")
print(f"{price3:010}")

Output:
price1 = 0000003.14
price2 = 0000987.65
price3 = 0000012.34

Explanation:
The zero before 10 tells Python to fill the available spaces with zeros instead of ordinary spaces.

4. LEFT JUSTIFICATION

We can align a value to the left by using the less-than symbol (<).

Example:
price = 3.14
print(f"{price:<10}")

Output:
price1 = 3.14      
price2 = 987.65    
price3 = 12.34     

Explanation:
The value is placed on the left side of the allocated space.

5. RIGHT JUSTIFICATION

We can align a value to the right by using the greater-than symbol (>).

Example:
price = 3.14
print(f"{price:>10}")

price1 = 3.14
price2 = 987.65
price3 = 12.34

Output:
price1 =       3.14
price2 =     987.65
price3 =      12.34

Explanation:
The value is placed on the right side of the allocated space. This is also the default alignment for numbers.

6. CENTER ALIGNMENT

We can align a value to the center by using the caret symbol (^).

Example:
price = 3.14
print(f"{price:^10}")

Output:
price1 =    3.14   
price2 =   987.65  
price3 =    12.34   

Explanation:
The value is positioned in the center of the allocated space.

7. DISPLAYING A PLUS SIGN

We can use the plus sign (+) to display a positive sign before positive numbers.

Example:
price = 100
print(f"{price:+}")

Output:
+100

Explanation:
The plus sign tells Python to display a sign for both positive and negative numbers.

8. USING A SPACE FOR POSITIVE NUMBERS

We can use a space instead of a plus sign for positive numbers.

Example:
price1 = 100
price2 = -100

print(f"{price1: }")
print(f"{price2: }")

Output:
 100
-100

Explanation:
Positive numbers receive a leading space, while negative numbers retain their negative sign.

9. THOUSANDS SEPARATOR

We can use a comma (,) to separate thousands when displaying large numbers.

Example:

price1 = 3000
price2 = 9870
price3 = 1200

print(f"{price1:,}")
print(f"{price2:,}")
print(f"{price3:,}")

Output:
3,000
9,870
1,200

10. COMBINING FORMAT SPECIFIERS

We can combine different formatting options to achieve the desired output.

Example:

price1 = 3000.14159
price2 = 9870.65
price3 = 1200.34

print(f"{price1:+,.2f}")
print(f"{price2:+,.2f}")
print(f"{price3:+,.2f}")

Output:
+3,000.14
+9,870.65
+1,200.34

Explanation:
- + displays a sign for positive numbers.
- , separates thousands.
- .2f displays two decimal places.

NOTE:
Format specifiers only change how a value is displayed. They do not change the original variable or its data type.
""")

print("""
------------------------------------------------------------
13. While Loops
------------------------------------------------------------

A while loop repeats a block of code as long as its condition is True. An if statement checks a condition and runs its block once; a while loop checks again after each repetition.

SYNTAX:
while condition:
    # Code to execute repeatedly

1. USING A WHILE LOOP TO CHECK USER INPUT

Suppose we want a user to enter their name. If they leave the input empty, we want to ask them again until they provide a name.

Example:

name = input("Enter your name: ")

while name == "":
    print("You did not enter your name.")
    name = input("Enter your name: ")
print(f"Hello, {name}")

Explanation:
1. The user is asked to enter their name.
2. Python checks whether the name is an empty String.
3. If the condition is True, the code inside the while loop executes.
4. The user is asked to enter their name again.
5. Python checks the condition again.
6. Once the user enters a name, the condition becomes False and the loop stops.
7. Python continues executing the code after the loop.

Example Output:

Enter your name:
You did not enter your name.
Enter your name:
You did not enter your name.
Enter your name: Alison
Hello, Alison

2. INFINITE LOOPS

An infinite loop occurs when a while loop continues running without reaching a condition that allows it to stop.

Example:

name = ""

while name == "":
    print("You did not enter your name.")

Explanation:
The variable name remains an empty String. Since its value never changes, the condition remains True and the loop continues indefinitely.

IMPORTANT:
You must provide a way for the condition to eventually become False. In the first example, we did this by asking the user to enter their name again inside the loop.

3. VALIDATING A USER'S AGE

We can use a while loop to ensure that a user enters a valid age.

Example:

age = int(input("Enter your age: "))

while age < 0:
    print("Age cannot be negative.")
    age = int(input("Enter your age: "))

print(f"You are {age} years old.")

Explanation:
1. The user enters their age.
2. Python checks whether the age is less than 0.
3. If the condition is True, the user is informed that their age cannot be negative.
4. The user is asked to enter their age again.
5. Once the age is 0 or greater, the condition becomes False and the loop ends.

Example Output:

Enter your age: -5
Age cannot be negative.
Enter your age: -10
Age cannot be negative.
Enter your age: 16
You are 16 years old.

IMPORTANT RULES:
- A while loop repeats code as long as its condition is True.
- The condition is checked before each repetition.
- Once the condition becomes False, the loop stops.
- Code inside a while loop must be indented.
- Make sure the condition can eventually become False to avoid an infinite loop.

============================================================
""")