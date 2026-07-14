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
            denominator = int(input("Enter the denominateur: "))
            print(numerator / denominator)
            break # exit the loop when successfull
            
        except ValueError:
            print('Invalid number input')
        except ZeroDivisionError:
            print("We can't divide by Zero")
        else:
            print("There we go")
    
        
    
    
    
    
    
    
    
main()