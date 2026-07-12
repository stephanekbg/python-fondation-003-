def main():
    
#     📌 Task

# Write a program that prints all numbers from 20 down to 0, but:

# Only print numbers divisible by 4
# Use one for loop with range()
# Do NOT use if num % 4 == 0 inside the loop (think smarter)


    for x in reversed (range(0,21, 4)):
        print(x)
    
    # i used the reversed function on top of the range function
    # then step with 4 to create the divisible by 4 numbers , then print them
    # range start at 0 , stps t 21 non-inclucisive , 4 step (inverted or reversed)
    
    
main()