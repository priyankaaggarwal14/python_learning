#Check Anagram (w/o sorting)
#Check whether two strings are anagrams of each other.

#Example:
#Input: "listen", "silent"
#Output: True

def anagram_string(s1:str,s2:str)-> bool:
    
    if len(s1)!=len(s2):
        return False
        
    freq = {}
    
    for ch in s1:
        freq[ch] =freq.get(ch,0)+1
        
    for ch in s2:
        if ch not in freq:
            return False
        freq[ch]-=1
        
        if freq[ch]<0:
            return False
            
    return True

s1 = "listen"
s2 = "silent"
print(anagram_string(s1,s2))

