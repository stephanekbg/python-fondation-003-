def main():
    
    # Let's work on Fail cases
    # Understand failure cases and why defensive programming matters
    # try / except is our defensive programming
    
    # items = ["apple", "banana", "cherry"]
    
    # Exercise 1 : Safe Input
    
    # try:
    #     number = int(input("Enter a Number: "))
    #     print(number)
        
    # except ValueError:
    #     print("Invalid input , please enter a number")
    # else:
    #     print("Valid Number")
    
    while True:
        try:
            numerator = int(input("Enter the numerator: "))
            break
        except ValueError:
            print("Input Error , Enter a valid input")
    while True:
        try:
            denominator = int(input("Enter the denominator: "))
            
            if denominator == 0:
                print("We can't divide by Zero")
                continue # prevents break to happen as long as denominator == 0 , and asks the user again
            break
        
        except ValueError:
            print("Input Error , Enter a valid input")
        
    print(numerator / denominator)      
        
    
        
    
    
    
    
    
    
    
main()