#Average of Subarrays of Size K

#Given an array and number k, find the average of all subarrays of size k.

#Example:
#Input: [1, 3, 2, 6, -1, 4, 1, 8, 2], k = 5
#Output: [2.2, 2.8, 2.4, 3.6, 2.8]


def avg_subarrays(l : list,k):
    window_sum = 0
    avg_list = []
    left =0
    for i in range(k):
        window_sum = l[i] + window_sum
        
    avg = window_sum/k
    avg_list.append(avg)
        
    for right in range(k,len(l)):
        window_sum = window_sum+ l[right]
        window_sum = window_sum-l[left]
        avg=window_sum/k
        left= left+1
        avg_list.append(avg)
    return avg_list
        
lst = [1, 3, 2, 6, -1, 4, 1, 8, 2]
print(avg_subarrays(lst,5))
