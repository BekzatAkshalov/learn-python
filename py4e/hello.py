# n = 5
# while n > 0 :
#     print(n)
#     n = n - 1
# print("Blastoff")


# a = 5
# b = 6
# c = a + b
# print(c)

# i = 42
# print(type(i))

# print(float(99)+100)


# name = input("Who are you?")

# print("My name is", name)

# age = input("How old are you?")

# print("I'm", age, "old")


# # convert elevator floors

# inp = input("Europe floor?")

# usf = int(inp) + 1
# print("US floor", usf)

# print(type(usf))


# hrs = input()
# rate = input()
# print(type(hrs))
# pay = float(hrs)/float(hrs)
# print(pay)

#conditional executions

# x = 5
# if x < 10:
#     print("Smaller")
# if x > 20:
#     print("Bigger")

# print("Finish")



# x = 5 
# if x == 5: 
#     print("Equals to 5")  #indenting takes 4 spaces or 1 tab
# if x > 4: 
#     print("Greater than 4")
# if x >= 5:
#     print("Greater than or equals 5")
# if x < 6: 
#     print("Less than 6")
# if x <= 5:
#     print("Less than or equals 5")
# if x != 6:
#     print("Not equal 6")



# x = 5
# print("Before 5")
# if x == 5:
#     print("Is 5")
#     print("It's still 5")
#     print("Third 5")
# print("Afterwards 5") #descrease to indicate end of block 
# print("Before 6")
# if x == 6:
#     print("Is 6")
#     print("Is still 6")
#     print("Third 6")
# print("Afterwards 6")

# x = 5
# if x > 2 :
#     print ("Bigger than 2")
#     print("Still bigger")
# print("Finished with 2")

# for i in range (5) :
#     print(i)
#     if i > 2 :                  #nested decision
#         print("Bigger than 2")
#     print("Done with", i)
# print("All Done")


# x = 42
# if x > 1 :
#     print("More than one")
#     if x < 100 :
#         print("less than 100")
# print("All done")


# x = 4

# if x > 2 : 
#     print("Bigger")
# else :
#     print("Smaller")
# print("All done with if else")

# #multi-way

# x = 0
# if x < 2 :
#     print("small")
# elif x < 10 :
#     print("medium")
# else :
#     print("Large")
# print("All Done")


# x = 15
# if x < 2 :
#     print("Small")
# elif x < 10 :     
#     print("Medium")
# elif x < 20 :   #executes then exit out of the block 
#     print("Big")
# elif x < 40 :
#     print("Large")
# elif x < 100 :
#     print("Huge")
# print("finished")

# x = 50
# if x < 2 :
#     print("Small")
# elif x < 20 :
#     print("Medium")
# print("Done")


# #the try / except Structure

# astr = "Hello Bob"
# try:
#     istr = int(astr)
# except:
#     istr = -1
# print("First", istr)


# astr = "1234"
# try:
#     istr = int(astr)
# except:
#     istr = -1
# print("Second", istr)



# rawstr= input("Enter a number:")
# try:
#     ival = int(rawstr)
# except:
#     ival = -1
# if ival > 0 :
#     print("Nice work")
# else: 
#     print("Not a number")




# number = input("What is your appartment number?")

# try :
#     appartment = int(number)
#     print("She lives in appartment", appartment)
# except:
#     appartment = int(number)
#     print("It's not a number")

# name = input("What is your name?")

# try: 
#     myname = str(name)
#     print("My name is", myname)
# except:
#     myname = str(name)
#     print("This is not a name")



hrs = input("Enter Hours:")
rate = input("Enter rate:")
h = float(hrs)
r = float(rate)

if h <= 40:
    pay = h * r
else:
    pay = 40 * r + (h - 40) * r * 1.5

print(pay)

# вариант try except
hrs = input("Enter Hours:")
rate = input("Enter rate:")

try:
    h = float(hrs)
    r = float(rate)
except:
    print("Error, please enter numeric input")
    quit()

if h <= 40:
    pay = h * r
else:
    pay = 40 * r + (h - 40) * r * 1.5

print(pay)