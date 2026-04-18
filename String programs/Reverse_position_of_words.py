# Reverse the position of word (Keep word same)
def reverse_position_of_word(s: str) -> str:
    if not s:
        return ""
    
    words = s.split()
    return " ".join(words[::-1])
  
  
if __name__ == "__main__":
    test_string = "python is good programming language"
    print(reverse_position_of_word(test_string))


# O/p : language programming good is python
