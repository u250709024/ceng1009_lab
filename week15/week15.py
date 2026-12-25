def divide(a,b):
    try:
        print("başlıyor")
        result = a/b
        print(f"sonuç: {result}")
    except ZeroDivisionError:
        print("sıfıra bölünme hatası")

    print("bitti")

divide(15,0)

def readposint():

    isWorking = True
    while isWorking:
        text = input("Enter a positive integer: ")
        try:
            a = int(text)
            if a > 0:
                return a
            else:
                print(f"{text} is not a positive integer")
        except ValueError:
            print(f"{text} is not a integer")

readposint()

def calculate(text):
    parts = text.split()
    if len(parts) != 3:
        return "hatalı ifade"
    op = parts[1]
    result = 0
    try:
        a = float(parts[0])
        b = float(parts[2])
        if op == "+":
            result = a + b
        elif op == "-":
            result = a - b
        elif op == "*":
            result = a * b
        elif op == "/":
            result = a / b
        else:
            print(f"{op} is not a valid operator")

    except ZeroDivisionError:
        print("Cannot divide by zero")
    except ValueError:
        print("not a number")
    return result

# True:
#    text = input("Enter a text: ")
#    if text == "q":
#        break
#    print(f"result: {calculate(text)}")

def process(data,index):
    try:
        value = data[index]
        result = 100 / value
    except IndexError:
        print("Index out of range")
    except ZeroDivisionError:
        print("Cannot divide by zero")
    else:
        print(f"sonuc : {result}")
    finally:
        print("işlem tamam")


prices = {"elma" : 10, "muz" : 2, "armut" : 20}
cart = {"elma" : 3, "muz" : "iki", "kiraz": 2, "armut": 1}

def totalcost(prices, cart):
    total = 0
    for item, quantity in cart.items():
        try:
            sayı = int(quantity)
            fiyat = prices[item]
            total += fiyat * sayı
        except ValueError:
            print(f"geçersiz miktar: {item}")
        except KeyError:
            print(f"listede olmayan ürün: {item}")
    return total

totalcost(prices, cart)

#6
def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("Tutar pozitif olmalı")
    if amount > balance:
        raise ValueError("Yetersiz bakiye")
    return balance - amount

balance = 500

try:
    amount = float(input("Çekmek istediğiniz tutarı girin: "))
    balance = withdraw(balance, amount)
    print("Yeni bakiye:", balance)
except ValueError as e:
    print(e)


"a başladı"
"b başladı"
"c başladı"
"c bitti"
result 5      value = 5
"b bitti"
value 5
"sonuç: 5"
"a bitti"
"---"
"a başladı"
"b başladı"
"c başladı"
"a hatayı yakaladı"
"a bitti"

