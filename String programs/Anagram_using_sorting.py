#Check Anagram (using sorting)
#Check whether two strings are anagrams of each other.

#Example:
#Input: "listen", "silent"
#Output: True

def anagram_string(s1:str,s2:str)-> bool:
    
    if len(s1)!=len(s2):
        return False
        
    s1 = sorted(s1)
    s2 = sorted(s2)
    
    return s1==s2
    

s1 = "listen"
s2 = "silent"
print(anagram_string(s1,s2))
