word = input("enter a letter or a number or a special character ")
length = len(word)

if length != 1 :
    print("You input should only put one chracter")
elif word.isalpha() :
    print("alphabet")
elif word.isdigit():
    print("Interger")
else :
    print("Special character")