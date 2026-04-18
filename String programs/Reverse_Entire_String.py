# Reverse entire String
def reverseEntireString(s: str) -> str:
    reversedString = ""
    for a in s:
        reversedString = a + reversedString
    return reversedString
        

string = "Python is good programming language"
reversedString = reverseEntireString(string)
print(reversedString)

#O/P : egaugnal gnimmargorp doog si nohtyP
