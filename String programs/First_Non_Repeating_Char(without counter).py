#First Non-Repeating Character (without counter)
#Find the first character in a string that does not repeat.

#Example:
#Input: "aaabbecd"
#Output: "e"

def non_repeating_char(s:str)-> str:
    freq = {}
    
    for ch in s:
        freq[ch] = freq.get(ch,0) + 1
        
    for ch in s:
        if freq[ch] == 1:
            return ch
        
    return None

s = "aaabbecd"
print(non_repeating_char(s))
