def main():
    
    # Let's Start wit Lists
    
    # Let's see List methods first
    
    # this is a List , []
    numbers = [3,1,5]
    
    # adding an element at the end of a list / to append
    
    numbers.append(4)
    print(numbers)
    
    # inserting an element at an index position in the list
    
    # first parameter is the index , second the element
    numbers.insert(0,9) 
    print(numbers)
    
    # removing a match in the list
    # the element u wish to remove should be present , else it's an error
    numbers.remove(9)
    print(numbers)
    
    # removing the last element / pop
    
    numbers.pop()
    print(numbers)
    
    # reversing the order 
    numbers.reverse()
    print(numbers)
    
    # counting occurences of element in a list , inside the () put the element u wnat to know occurences for
    print(numbers.count(1))
    
    # sorting in place
    numbers.sort() # ascending order
    print(numbers)
    
    
     # sorting in place
    numbers.sort()
    print(numbers)
    
    # finding position the list / index
    print(numbers[0])
    
    
    
    
main()