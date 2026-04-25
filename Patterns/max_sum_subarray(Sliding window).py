#max sum of 3 element subarray
#Sliding window

def max_sum_subarray(arr,k):
    window_sum = 0
    max_sum = 0
    
    for i in range(k):
        window_sum = window_sum+arr[i]
    
    max_sum = window_sum
    
    for i in range(k,len(arr)):
        window_sum = window_sum + arr[i]
        window_sum = window_sum - arr[i-k]
        
        max_sum = max(window_sum , max_sum)
    
    return max_sum
    

arr = [2,1,5,1,3,2]
k = 3
max_sum = max_sum_subarray(arr,k)
print(max_sum)


#o/p : 9
