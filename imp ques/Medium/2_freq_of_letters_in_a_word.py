# Find frequency of each character in a string 
# "banana" → {b:1, a:3, n:2} 
wo = input("Enter the word: ")
freq = {}

for ch in wo:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1

for key, values in freq.items():
    print(f"{key} : {values}")