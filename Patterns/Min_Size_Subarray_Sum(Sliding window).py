#Minimum Size Subarray Sum (Variable Window)
#Example:
#Input: arr = [2,3,1,2,4,3], target = 7
#Output: 2

def smallest_subarray_sum(arr,target):
    left=0
    window_sum = 0
    min_length =  float('inf')
    
    for right in range(len(arr)):
        window_sum = window_sum+arr[right]
        
        while window_sum >= target:
            min_length = min(min_length,right-left+1)
            window_sum = window_sum-arr[left]
            left+=1
            
    return min_length
       
    

arr = [2,3,1,2,4,3]
target = 7
min_length = smallest_subarray_sum(arr,target)
print(min_length)

