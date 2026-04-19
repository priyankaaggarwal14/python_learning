#First Non-Repeating Character (Using counter)
#Find the first character in a string that does not repeat.

#Example:
#Input: "aaabbecd"
#Output: "e"

from collections import Counter
def non_repeating_char(s:str)-> str:
    counts = Counter(s)
    
    for ch in s:
        if counts[ch] ==1:
            return ch
    
    return None
    

s = "aaabbecd"
print(non_repeating_char(s))
