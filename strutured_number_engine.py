def main():
    
    
    # Let's get the N from the User
    
    N = int(input("Enter  number for N: "))
    
    # we need an iteration from 1 to N , and label even/odds
    # let's use range and list comprehension
    # let's get started
    
    # squares
    structured_number_engine = [
       {
           "number": x,
           "label": "even" if x % 2 == 0 else "odd",
           "square": pow(x , 2),
           "cube": pow(x, 3)
       }
        for x in range(1, N + 1)
    ]
    
    print(structured_number_engine)
    
    # to explain clearly
    # we get N from the user
    # we isolate the for x in range...
    # at the top we work on filtering ( even/odd )
    # then Proceed with transformation (square/cubes)
    # we label the number the odd/even and display both squares and cubes
    
    
main()