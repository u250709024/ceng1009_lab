mylist = [76,92,3, "hello",True, 4,76]

#Starting with the list of the previous exercise, write Python statements to do the following: ● Append “apple” and 76 to the list. ● Insert the value “cat” at position 3. ● Insert the value 99 at the start of the list. ● Find the index of “hello”. ● Count the number of 76s in the list. ● Remove the first occurrence of 76 from the list. ● Remove True from the list using pop and index.

mylist.append("apple")
mylist.append(76)
mylist.insert(2,"cat")
mylist.insert(0,99)
mylist.index("hello")
mylist.count(76)
mylist.remove(76)
mylist.pop(mylist.index(True))

print(mylist)

#Write a function sum_of_squares(xs) that computes the sum of the squares of the numbers in the list xs. For example, sum_of_squares([2, 3, 4]) should return 4+9+16 which is 29

def sum_of_squares(numbers):
    answer = 0
    for number in numbers:
        answer += number**2
    return answer

print(sum_of_squares([5,12]))

#Sum up all the even numbers in a lis

def sum_up_even(numbers):
    answer = []
    for number in numbers:
        if number % 2 == 0:
            answer.append(number)
    return answer

print(sum_up_even([5,12,8,6,21]))

#Count how many words in a list have length 5

def count_the_lenght(list):
    answer = 0
    for item in list:
        if len(item) == 5:
            answer += 1
    return answer

print(count_the_lenght(["apple","banana","kalem","araba","ucak"]))

#Sum all the elements in a list up to but not including the first even number.

def sum_until_first_even(list):
    answer = 0
    for item in list:
        answer += item
        if item % 2 == 0:
            break
    return answer

print(sum_until_first_even([5,11,9,6,21]))

#Count how many words occur in a list up to and including the first occurrence of the word “sam

def count_until_first_sam(list):
    answer = []
    for item in list:
        answer.append(item)
        if item == "sam":
            break
    return len(answer)

print(count_until_first_sam(["apple","banana","kalem","araba","sam","ucak"]))

#Write a function replace(s, old, new) that replaces all occurrences of old with new in a string s:


def replace(text, old, new):
    new_text = text.split(old)
    return new.join(new_text)

print(replace("I love spom! Spom is my favourite food. Spom, spom, spom, spom, yum!", "om", "ommm"))

#Write a Python function named max that takes a parameter containing a nonempty list of integers and returns the maximum value. (Note: there is a builtin function named max but pretend you cannot use it.)

def find_max(list):
    answer = 0
    for item in list:
        if item > answer:
            answer = item
    return answer

print(find_max([550,1240,330,1241,335]))


#I swear it's not AI.
