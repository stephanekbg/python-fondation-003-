def main():
    
    temps = [12, 25, 8, 30, 15, 40]
    
    # Increases every temperature below 20°C by +5
    # Decreases every temperature above or equal to 30°C by -3
    # Leaves all other values unchanged
    # Modifies the original list directly (no new list)
    
    # Using Range
    # note that i here is the index
    for i in range(len(temps)):
        if temps[i] >= 30:
            temps[i] -= 3
            print(temps[i])
        elif temps[i] < 20:
            temps[i] += 5
            print(temps[i])
        else:
            print(temps[i])
    
    # proof that we have modified the list
    # not created a new one 
    print(temps)
        
    
    
main()