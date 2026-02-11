""" python introduction tutorial
Q1. What is Python?
A1. Python is a high-level, interpreted programming language known for its simplicity and readability. It was created by Guido van Rossum and first released in 1991. Python supports multiple programming paradigms, including procedural, object-oriented, and functional programming. It has a large standard library and a vibrant ecosystem of third-party packages, making it suitable for a wide range of applications, from web development to data analysis and artificial intelligence.

* web development(server-side)
* software development
* mathematics
* system scripting

Q2.What can Python do?
Python can be used on a server to create web applications.
Python can be used alongside software to create workflows.
Python can connect to database systems. It can also read and modify files.
Python can be used to handle big data and perform complex mathematics.
Python can be used for rapid prototyping, or for production-ready software development.

Q3.Why Python?
Python works on different platforms (Windows, Mac, Linux, Raspberry Pi, etc).
Python has a simple syntax similar to the English language.
Python has syntax that allows developers to write programs with fewer lines than some other programming languages.
Python runs on an interpreter system, meaning that code can be executed as soon as it is written. This means that prototyping can be very quick.
Python can be treated in a procedural way, an object-oriented way or a functional way.

Q4.Good to know
The most recent major version of Python is Python 3, which we shall be using in this tutorial.
In this tutorial Python will be written in a text editor. It is possible to write Python in an Integrated Development Environment, such as Thonny, Pycharm, Netbeans or Eclipse which are particularly useful when managing larger collections of Python files.

Q5.Python Syntax compared to other programming languages
Python was designed for readability, and has some similarities to the English language with influence from mathematics.
Python uses new lines to complete a command, as opposed to other programming languages which often use semicolons or parentheses.
Python relies on indentation, using whitespace, to define scope; such as the scope of loops, functions and classes. Other programming languages often use curly-brackets for this purpose.
"""
#Topic: Python Syntax
# As we learned in the previous page, Python syntax can be executed by writing directly in the Command Line

# Example of Python syntax
print("Hello, World!")


# Q7. Python Indentation
#Python uses indentation to indicate a block of code. This is important because it defines the scope of loops, functions, and classes. The standard practice is to use four spaces for each level of indentation.

# Example of Python indentation
if 5 > 2:
    print("Five is greater than two!")

# Python Variables
# In Python, variables are created when you assign a value to it:
x=5
y= "Hello, World!"
print(x)
print(y)

#Topic:Python Statements
"""A computer program is a list instructions to be executed by a computer.
in a programming language these programming instructions are called statements.
the following statement is a print the python is fun to the s creen:"""
"""
# Example of a Python statement
print("Python is fun!")

# Many statements in python statements
Most python programs contain many statements.
the statements are executed one by one in the same order as they are written.
"""
# Example of multiple Python statements
print("Hello, World!")
print("Welcome to Python programming!")
print("learning python is fun!")

# Example 2
print("Hello") ; print("How are you?"); print("Bye bye!")

# Example 3
# print("Python is fun!") print("Really")
"""Print without a new line
By default, the print() function adds a new line at the end of the output. To avoid this, you can use the end parameter of the print() function. By setting end to an empty string, you can print without adding a new line.
if you want to print multiple words on the same line, you can use the end parameter:
"""
#Topic: python output /print function
print("Hello, ", end="")
print("I will print on the same line.")
# Python output Numbers
print(3)
print(340)
print(50000)

# Example: you can do math inside the print(.).function
print(3+5)
print(2*5)

# Example: Mix Text and numbers:
# you can combine text and numbers in one output by separating them with a comma:
print("I am",45,"years old.")
