word = input("Enter any word: ")

character = input("Enter a character here: ")

i = 0
num = 0

while(i < len(word)):
    if(word[i] == character):
        num = num + 1
    i = i + 1

print("The number of times the character appeared in the word is", num)