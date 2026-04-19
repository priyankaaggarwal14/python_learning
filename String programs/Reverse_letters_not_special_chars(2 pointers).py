# Reverse only letters not special chars : two pointers
def reverse_word_only(s: str) -> str:
    if not s :
        return ""
    s = list(s)
    left , right = 0,len(s)-1
    while(left<right):
        if not s[left].isalpha():
            left+= 1
        elif not s[right].isalpha():
            right-= 1
        else:
            s[left] , s[right] = s[right],s[left]
            left+= 1
            right-= 1
    return "".join(s)
  
if __name__ == "__main__":
    test_string = "@py.th$o.n"
    print(reverse_word_only(test_string))



# O/p : @no.ht$y.p
