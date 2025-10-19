list = [20 , 3 , 9 , 12 , 1 , 5 ]
print(f"Before Sorting : {list}")

def insertion_sort (arr) :
    for i in range (1 , len(arr)) : 
        x = arr[i]
        j = i-1
    
        while j >= 0 and arr[j] > x :
            arr [j+1] = arr[j] 
            j-= 1
            arr[j+1] = x
        
 
    return arr

insertion_sort(list)  
print(f"After Sorting : {list}")