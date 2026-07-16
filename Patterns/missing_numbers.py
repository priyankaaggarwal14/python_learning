
#Input : [1,2,5,6,7,10,11,12]
#Output : [3, 4, 8,9]

def missing_numbers(lst):
    missing_result = []
    max_value = max(lst)
   
    for i in range(1, max_value + 1):
        if i not in lst:
            missing_result.append(i)

    return missing_result
    
            
lst = [1,2,5,6,7,10,11,12]
print(missing_numbers(lst))
