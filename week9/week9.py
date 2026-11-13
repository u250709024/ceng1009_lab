import string
#Now write the function is_odd(n) that returns True when n is odd and False otherwise.


def is_odd(x):
    if x % 2 == 1: return True
    else: return False

#3 criteria must be taken into account to identify leap years: - The year is evenly divisible by 4; - If the year can be evenly divided by 100, it is NOT a leap year, unless; - The year is also evenly divisible by 400. Then it is a leap year. Write a function that takes a year as a parameter and returns True if the year is a leap year, False otherwise.

def is_leap(x):
    if x%4 == 0:
        if x%100 == 0:
            if x%400 == 0:
                return True
            else: return False
        else: return True

#Write a function print_triangular_numbers(n) that prints out the first n triangular numbers. A call to print_triangular_numbers(5) would produce the following output: 1 1 2 3 3 6 4 10 5 15 (hint: use a web search to find out what a triangular number is.)

def print_triangular_numbers(x):
    array = []
    for a in range(x):
        array.append((a*(a+1))/2)
    print(array)

#Write a function, is_prime, that takes a single integer argument and returns True when the argument is a prime number and False otherwise.

def is_prime(x):
    for a in range(2, x):
        if x%a == 0:
            print(a)
            return False
        else: return True

#print(is_prime(6516555177))

#Write a function that reverses its string argument.

def reverse_string(text):
    new_text = text[::-1]
    print(new_text)

#reverse_string("patates")

#Write a function that removes all occurrences of a string from another string.

def remove_substring(main_string, second_string):
  return main_string.replace(second_string, "")

#print(remove_substring("selamlar arkadaşlar","selam"))

#Write a function that implements a substitution cipher. In a substitution cipher one letter is substituted for another to garble the message. For example A -> Q, B -> T, C -> G etc. your function should take two parameters, the message you want to encrypt, and a string that represents the mapping of the 26 letters in the alphabet. Your function should return a string that is the encrypted version of the message

def substition_cipher(text):
    text = text.lower()
    new_text = text
    alphabet = string.ascii_lowercase
    reversed_alphabet = alphabet[::-1]
    i = 0

    for char in text:
        if char == " ":
            text = text.replace(char, " ")

        else:
            index = alphabet.index(char)
            text = text.replace(char, reversed_alphabet[index])

    return text

print(substition_cipher("elma armut"))

#Write a function called remove_dups that takes a string and creates a new string by only adding those characters that are not already present. In other words, there will never be a duplicate letter added to the new string

def remove_dups(text):
    new_text = ""
    for char in text:
        if char in new_text:
            pass
        else:
            new_text += char
    return new_text

print(remove_dups("selaamlaaağğrrrr"))