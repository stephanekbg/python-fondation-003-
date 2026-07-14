# python-fondation-003-

let's talk loops for , while break and continue , data stuctures like dict , list and tuples , including comprehension

# Lists

think of them as dynaic containers

ordered , mutable and allows duplicates

here are the essential Methods used for Lists

## List Methods

numbers = [3, 1, 5]
numbers.append(x) → add at end
numbers.insert(i, x) → insert at position
numbers.remove(x) → remove first match
numbers.pop() → remove last (or by index)
numbers.sort() → sort in-place
numbers.reverse() → reverse order
numbers.count(x) → count occurrences
numbers.index(x) → find position

# For Loops

Formula:
for variable in iterable: # logic

A for loop is:

“Take each element from a sequence, one by one, and do something”

## Range

With range:
range(start, stop, step)

👉 Generates numbers:

starts at start
stops before stop
increments by step

## index based access

for i in range(len(data)): # access data[i]

# List Comprhension

[expression for item in iterable if condition]

# List comprehension

    # is basically Loop + transformation

    sometimes we transform , sometimes we don't

    but at any case the formula doesn't change we can use the if statement on the definition , but not always ,
    it depends on the situation


    the if part : is like or serve as a filter and

    the expression part , serve as transformation , if needed
    or it can just render the filtered solution

    The need for List comprehension occur in these situations

    - modifier an existing list
    - filtering an existing ist
    - both filtering and modifying an existing list
    - it's Pythonic
    - when you want to create a new list based on an existing one

    List comprehension =

[ TRANSFORM for item in iterable if FILTER ]
FILTER → decides if the item is included
TRANSFORM → decides what the item becomes

$$
structured number engine

    # BUILD — Structured Number Engine

        # Build a system that:

        # iterates from 1 to N
        # labels each number (even/odd)
        # transforms values (square, cube, etc.)
        # stores results in a list
        # Think:
        # what structure holds results?
        # where does transformation happen?

    # Answers:
    the structure that holds results is a list with dictionaries inside

    the transformation happen , in the cubes and squares , label and number are just for visuals regarding the filtering with the if statement




$$

## 🧠 What is try / except?

It’s how Python handles errors without crashing your program.

👉 Instead of stopping execution, you catch the error and handle it.

🔁 Basic Structure
try: # code that might cause an error
except: # what to do if an error happens

- so inside the try block:
  we put everything that may cause error
- that we catch the error with a specific expect block : and provide insight (print a message or some) ; note that we can have multiple except block based on different expectations

the we have an else block : this runs only if there is no error

and we have an optional final block:
this runs no matter what but more on this later

()
Think of it like this:

try → “attempt this”

except → “if it fails, do this instead”

else → “if it works, do this”

finally → “always do this”

: don't fall on the trap of catching every error , expect something based on what you're building and have a specific cath for that particular thing

When dealing with loops , in terms of looping until we get the right input for example

the else block is not useful , since we can break inside the try block after we're done with whaat needs to be done

s in this specific situation we don't need the else block
