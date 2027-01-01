print("""
============================================================
                    PYTHON STUDY NOTES
============================================================
""")

print("""
============================================================
                    LOGICAL OPERATORS
============================================================
""")

print("""Logical Operators allow one to operate multiple operators. We'll be dicussing three."
"and, or and, not.

1.  With 'or' you can check more than one condition. if ATLEAST one is true, the entire statement is true.

Example
temp = 10
sunny = True

if temp >= 26 <= 50 or sunny:
    print("You can go outside!")
else:
    print("You can't go outside.")

Output:
You can go outside.

NOTE: Even if the temperature is 10 Celisus, as long as the other statement is true Pythton sees the whole statement as true

2.  With 'and' you can link two conditions together. if only one condition is true, the entire statement is false. if both conditions are true the entire statement true.

Example 1

temp = 25
sunny = True

if temp >= 50 and sunny:
    print("The weather is too hot.")
else:
    print("You can go outside.")

Output:
You can go outside.


Example 2

temp = 15
cold = False

if temp <= 15 and cold:
    print("The weather is cold.")
else:
    print("You can go outside.")

Output:
You can go outside.

3.  With 'not' you can invert the condition of a statement. eg in example 2, if we use not cold It prints the first condition. ie if the initial statement was true it changes it to false

Example:

temp = 15
cold = False

if temp <= 15 and not cold:
    print("The weather is cold.")
else:
    print("You can go outside.")

Output:

The weather is cold.

""")

print("""
============================================================
                    "STRING INDEXING"
============================================================
""")
