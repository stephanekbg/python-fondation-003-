def main():
    
    # Given this list:
    names = ["Alice", "Bob", "Charlie", "Diana", "Eve"]
    
    # Print 
    
    # 0 → Alice
    # 1 → Bob
    # 2 → Charlie
    # 3 → Diana
    # 4 → Eve
    # You must solve this TWICE:

    # Using range()
    # WITHOUT using range()
    
    
    # Method 1 without range
    
    # we need to use enumerate , and therefore
    # have both index and name
    
    for index , name in enumerate(names):
        print(index, "->", name)
        
    # Method 2 using range
    for x in range(len(names)):
        print(x , "->", names[x])
        
    
main()