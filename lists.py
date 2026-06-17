def main():
    # Let's talk lists
    
    # this is a list
    nums = [1,2,3] 
    
    # Accessing elements through indexing
    
    print(nums[0])
    print(nums[1])
    print(nums[2])
    
    # Modifying Elements
    # we changed index 0 element with 33
    nums[0] = 33
    
    print(nums[0])
    
    # Adding Elements
    
    # # Adding at the end of a list
    nums.append(6)
    
    print(nums[3])
    
    # # adding element at an index , basically replacing
    # first parameter for the index position , second for the actual element
    nums.insert(3 , 8)
    
    print(nums[3])
    
    # Removing elements
    
    
main()