def main():
    
    data = [10, 20, 30]
    
    # Perform the following operations step by step:

    # Add 40 to the end
    # Insert 15 at index 1
    # Remove the last element
    # Print the final list
    
    # 1 add 40 to the end
    data.append(40)
    print(data)
    
    # 2. insert 15 at index 1 insert(index , element)
    data.insert(1 , 15)
    print(data)
    
    # 3. remove the last element 
    data.pop()
    print(data)
    
    # 4. print the final list
    print(data)
    
main()