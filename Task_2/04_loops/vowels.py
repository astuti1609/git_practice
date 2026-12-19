word = input("Enter a word: ")
count = 0

for letter in word.lower():
    if letter in "aeiou":
        count = count + 1

print("Number of vowels:", count)
