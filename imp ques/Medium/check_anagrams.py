# Check if two strings are anagrams 
# "listen" and "silent" → True
wo = input("Enter the word: ")
wo2 = input("Enter the word: ")

freq = {}

for ch in wo:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1

for key, values in freq.items():
    print(f"{key} : {values}")
freq2= {}

for ch in wo2:
    if ch in freq2:
        freq2[ch] += 1
    else:
        freq2[ch] = 1

for key, values in freq2.items():
    print(f"{key} : {values}")

if freq == freq2:
    print("Yes they both are anagrams!")
else:
    print("No they are not")


