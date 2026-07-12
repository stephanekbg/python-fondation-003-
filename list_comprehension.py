def main():
    
    # List comprehension
    
    # is basically Loop + transformation
    
    # base formula
    # [expression for item in iterable if condition]
    
    
    # Examples:
    squares = [pow(x,2) for x in range(10)]
    for x in squares:
        print(x)
        
    
    # Example 2
    
    numbers = [3, 10, 7, 18, 5, 20]
    
    # Create a new list where:

    # Only numbers greater than 8 are kept
    # Each kept number is squared
    
    # Answer 
    
    new_numbers = [numb * numb for numb in numbers if numb > 8]
            
    print(new_numbers)
    
    
    # Example 2
    
    words = ["data", "science", "AI", "model", "deep", "learning"]
    
    # Create a new list that:

    # Keeps only words with length ≥ 5
    # Transforms them into uppercase
        
    # Answer : using list comprehension
    
    uppercase_words = [word.upper() for word in words if len(word) >= 5]
    
    print(uppercase_words)
    
    # Basically if the word is in the existing words list , and its length >= 5 , 
    # Make it uppercase and out it on the new list
    
    # using for loop
    
    new = []
    
    for x in words:
        if len(x) >= 5:
            new.append(x.upper())
    print(new)
    
    # List comprehension still better
main()