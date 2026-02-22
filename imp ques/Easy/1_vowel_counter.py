word = list(input("Enter the word: ").lower())
print(word)
count = 0
for i in word:
    if i == "a" or i == "e" or i == "i" or i == "o" or i == "u":
        count += 1


print("No of vowels:", count)


word = input("Enter the word: ").lower()

count = 0
for i in word:
    if i in "aeiou":
        count += 1

print("No of vowels:", count)