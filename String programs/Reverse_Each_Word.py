# Reverse each word (Keep order same)
def reverse_each_word(s: str) -> str:
    if not s:
        return ""
    
    words = s.split()
    reversed_words = [word[::-1] for word in words]
    
    return " ".join(reversed_words)
    
    
  
if __name__ == "__main__":
    test_string = "python is good programming language"
    print(reverse_each_word(test_string))


# O/P : nohtyp si doog gnimmargorp egaugnal
