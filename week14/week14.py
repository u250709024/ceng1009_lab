import turtle


#1 ve 2
studentdata = open("studentdata.txt","rt")

for i in studentdata.readlines():
    values = i.split()
    name = values[0]
    scores = []
    for item in values[1:]:
        scores.append(int(item))

    print(f"name: {name}, scores: min: {min(scores)} max: {max(scores)} avg: {sum(scores)/len(scores)}")

#3
mystery = open("mystery.txt","rt")
trt = turtle.Turtle()
scr = turtle.Screen()

def drawsomething():
    for line in mystery.readlines():
        line = line.strip()
        if line == "UP":
            trt.penup()
        elif line == "DOWN":
            trt.pendown()
        else:
            coords = line.split()
            print(coords)
            #trt.goto(int(coords[0]),int(coords[1]))

#drawsomething()

#4

fivenumbers = open("fivenumbers.txt","a+")
numbers = []
#for i in range(5):
#    inputt = input("Enter number: ")
#    numbers.append(int(inputt))
#fivenumbers.write(str(numbers))


#5
pythonfile = open("python_text.txt","rt")
numbbersofpyton = 0
for i in pythonfile.readlines():
    for j in i.split():
        if j == "Python":
            numbbersofpyton += 1

print(numbbersofpyton)

#6

def sort_students():
    file = open("students.txt", "r")
    students = []

    for line in file.readlines():
        students.append(line.strip())

    file.close()

    students.sort()

    out_file = open("sorted_students.txt", "w")

    for student in students:
        out_file.write(student + "\n")

    out_file.close()


sort_students()

#7.

def remove_blank_lines(source, destination):
    in_file = open(source, "r")
    out_file = open(destination, "w")

    for line in in_file.readlines():
        if line.strip() != "":
            out_file.write(line)

    in_file.close()
    out_file.close()

#8.

def filter_even(filename):
    file = open(filename, "r")

    for line in file.readlines():
        num = int(line.strip())
        if num % 2 == 0:
            print(num)

    file.close()


scr.exitonclick()
