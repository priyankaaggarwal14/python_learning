
#Input : a4b3c2d1
#Output : aaaabbbccd

def string_decompression(s):
    result = ""
    
    for i in range(0,len(s),2):
        count = int(s[i+1])
        result = result+(s[i]*count)
        
    return result


print(string_decompression("a4b3c2d1"))
