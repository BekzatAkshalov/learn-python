def thing():
    print("Hello")
    print("Fun")
thing()
print('Zip')
thing()

big = max("Hello world")
print(big)

def greet(lang):
    if lang == "es":
        print("Hola")
    elif lang == "fr":
        print("Bonjour")
    elif lang == "ch":
        print("Nihao")
    else:
        print("Hello")

greet("es")
greet("fr")
greet("ch")
greet("kz")

def greeting(name) :
    if name == "Ivan" :
        print("Hello", name)
    elif name == "Artem" :
        print("Hello", name)
    else :
        print("Salem", name)
greeting("Tamerlan")

def greet():
    return "Hello"
print(greet(), "Gleen")
print(greet(), "Master")

def greeting(lang):
    if lang == "kz" :
        return "Salem"
    elif lang == "ru":
        return "Privet"
    elif lang == "eng":
        return "Hello"
    else :
        return "Xin Chao"

print(greeting("ru"), "Gaziza")

def addtwo(a, b):
    added = a + b
    return added

print(addtwo(3, 5))

# x = addtwo(3, 5)
# print(x)

def love(human1, human2):
    in_love = human1 + " in love with " + human2
    return in_love
print(love("Diem", "Bekzat"))

def stuff():
    print('Hello')
    return
    print('World')

stuff()