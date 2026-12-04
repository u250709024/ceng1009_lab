#You are given two lists: list1 = [1, 2, 3, 4] and list2 = ["Red", "Green", "Black"]. Write a Python function that combines these two lists into a single list and prints the final list.

def combine_function(a,b):
    result = []
    for i in a:
        result.append(i)
    for i in b:
        result.append(i)
    return result

list_a = [1,2,3,4,5]
list_b = [3,4,5,6,7]

#Given two lists: list_a = [1, 2, 3, 4, 5] list_b = [3, 4, 5, 6, 7] Write a Python function that checks each element in list_a and prints the elements that also appear in list_b.

def check_lists(a,b):
    result = []
    for i in a:
        for j in b:
            if i == j:
                result.append(i)
    return result

print(check_lists(list_a,list_b))

#A list is called a palindrome if it reads the same backward as forward. For example: [1, 2, 3, 2,

def check_palindrome(a):
    reversed_list = []
    for elem in a:
        reversed_list.insert(0,elem)
    if a == reversed_list:
        print("Palindrome")
    else:
        print("Not Palindrome")

#Write a Python function named second_largest(lst) that returns the second largest number in a list.

def second_largest(arr):
    largest = max(arr)
    second = None
    for elem in arr:
        if elem != largest:
            if second == None or elem > second:
                second = elem
    return second

print(second_largest([10,3,8,10,2]))

#Write a Python function named filter_range(lst) that takes a list of numbers and returns a new list containing only the numbers that fall between 10 and 50 (inclusive).

def filter_range(a):
    result = []
    for i in a:
        if i >= 10 and i <= 50:
            result.append(i)
    return result

print(filter_range([10,3,8,10,2,48,51,50,15,25,45]))

#String interleaving is the process of combining two strings by taking one character from each string alternately, starting with the first string. For example, interleaving "ABC" and "123" produces "A1B2C3". Define a function called interleaveStrings(s1, s2) that takes two strings of equal length and returns their interleaved version starting with the first letter of the first string passed. For example: interleaveStrings("ABC", "123") returns "A1B2C3" and interleaveStrings("CAT", "DOG") returns "CDAOTG"

def interleave_string(s1,s2):
    result = []
    for i in range(len(s1)):
        result.append(s1[i])
        result.append(s2[i])
    return result

print(interleave_string("CAT","DOG"))

#A Strong Number is a positive integer that is equal to the sum of the factorials of its digits. For example, 145 (1!+4!+5!=1+24+120=145) is a strong number, while 123 (1!+2!+3!=1+2+6=9≠123) is not. Based on this information; a) Define a function called factorial(n) that takes a non-negative integer n as a parameter and returns its factorial. Do not use the built-in math.factorial() function. b) Define another function called isStrong(n) that takes a positive integer n as a parameter and checks whether it is a strong number. The function should use the factorial function defined in part (a) and return True if the number is a Strong Number and False otherwise.

def factorial(n):
    sum = 1
    for i in range(1,n+1):
        sum = sum * i
    return sum

def isStrong(n):
    sum = 0
    for i in str(n):
        sum += factorial(int(i))
    if sum == n:
        return True
    else:
        return False

# (30 pts) Write a Python program that repeatedly asks the user to enter exam scores until the user enters -1. You may assume that all scores entered, except -1, are integers between 0 and 100. A student passes the exam if their score is greater than or equal to 60. The program should count and display the number of students who passed and failed the exam. Extend your program to calculate and display the average score of all students. If no scores are entered, the program should display "No scores entered" instead of the average. For example, the program should produce the following output for the given inputs:

matches = 0
passed= 0
failed = 0
average = 0
matches_sum = 0
match = True

while match == True:
    ntt = int(input("Enter a number: "))
    if ntt == -1:
        match = False
    elif ntt >= 60:
        matches += 1
        matches_sum += ntt
        passed += 1
    else:
        failed += 1
        matches += 1
        matches_sum += ntt

print(f"passed: {passed}")
print(f"failed: {failed}")
if matches == 0:
    average = "No scores Entered."
else:
    average = matches_sum / matches
print(f"average: {average}")