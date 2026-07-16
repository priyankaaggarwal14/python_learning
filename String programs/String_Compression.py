
#Input : a4b3c2d1 aaaabbbccd
#Output : aaaabbbccd

def string_compression(input_s):
    count = 1
    result = []
    
    for i in range(1,len(input_s)):
        if input_s[i] == input_s[i-1]:
            count+=1
            
        else:
            result.append(input_s[i-1]+str(count))
            count = 1
            
    result.append(input_s[-1]+str(count))
    
   
    return  "".join(result)

    
    
string1 = "aaaabbbccd"
print(string_compression(string1))
    
