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
