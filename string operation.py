s = input("Enter a string: ")

#Reversed string
reversed_s = s[::-1]
print("\nReversed string:",reversed_s)

#Palindrome check
s_clean = ''.join(c.lower() for c in s if c.isalnum())
is_palindrome = s_clean == s_clean[::-1]
print("Is Palindrome?:", is_palindrome)

#Vowel count
vowels = 'aeiouAEIOU'
vowels_count = sum(1 for c in s if c in vowels)
print("Vowel count:", vowels_count)

#String without whitaspace
no_whitespace = ''.join(s.split())
print("String without whitespace:", no_whitespace)

#Capitalize words
capitalized_words = s.title()
print("Capitalized_words:", capitalized_words)

#String statistics
length = len(s)
num_words = len(s.split())
num_digits = sum(c.isdigit() for c in s)
num_uppercase = sum(c.isupper() for c in s)
num_lowercase = sum(c.islower() for c in s)

print("\nString Statistics:")
print(f" length: {length}")
print(f" num_words: {num_words}")
print(f" num_vowels: {vowels_count}")
print(f" num_digits: {num_digits}")
print(f" num_uppercase: {num_uppercase}")
print(f" num_lowercase: {num_lowercase}")