# print("Hello, I am sumit hawlader")

# if(5>2):
#   print("5 is greater than 2")

# if(5>2):
#   print("5 is greater than 2")
#   print("Have to use same number of spaces in the same block of code")
# if(7>5):
#        print("It's not possible")
#        print('For the number of spaces, it has to be atleast 1 spaces')

# x=5
# y="sumit hawlader"

# #This is a statement
# print(x)
# print(y)

"""
print(50)
print(50+40)
print("I am sumit hawlader",23,"years old")
"""

# x=5
# X="john"
# print(type(x))
# print(type(X))


# a=float(3)
# print(a)

# x,y,z = "Orange","Banana","Apple"
# print(x)
# print(y)
# print(z)

# x=y=z="fruite"
# print(x)
# print(y)
# print(z)

# fruites=["apple","banana","bluebarrey"]
# x,y,z=fruites
# print(x)


# x="python is awesome"
# print(x)

"""
x="sumit"
y="hawlader"
print(x,y)

print(x+y)
"""

"""
x="awesome"
def myfunc():
    print("the x is",x)

myfunc()
"""


"""
x="awesome"

def myfunc():
    x="Bad"
    print(x)

myfunc()
print(x)
"""

"""
def myfunc():
    global x
    x="awesome"
  
myfunc()
print(x)
"""

"""
x="awesome"
def myfunc():
    global x
    x="bad"
    print(x)

myfunc()
print(x)
"""

"""
x=5
y=5.6
z=4j

a=float(x)
b=int(y)
c=complex(x)

print(type(x))
print(type(y))
print(type(z))

print(type(a))
print(type(b))
print(type(c))
"""

"""
import random
print(random.randrange(1,10))
"""

"""
x=int(1.2)
y=int(2)
z=int('3')
print(x)
print(y)
print(z)


a=str('3')
print(a)


b=float(2)
print(b)
"""

"""
print("My name is 'sumit hawlader'")
print('My name is "sumit hawlader"')
"""


# a="Hello"
# print(a)

# b="""
# My name is sumit hawlader.
# I am third year student and 
# my dream is big like as a swe in tech company.
# """
# print(b)

"""
a="Hello world"
print(a[1])
"""

# for x in "banana":
#     print(x)

"""
a="Hello, world "
print(len(a))
"""

# a="My name is sumit hawlader and my dream is big"
# print('dream' in a)

"""
b="My name is sumit hawlader and I have a big dream"
if "dream " in b:
    print("yea, it's present")
else:
    print("No, its not present")

"""

# a="My name is sumit hawlader and I have a super dream"
# print("small" not in a)

"""
b="My name is sumit hawlader and i have a big dream"
if "small" not in b:
    print("yea, small isnot present")
else:
    print("yea, small is present")

"""

# b="Hello, world"
# print(b[2:5])

# a="sumit hawlader"
# print(a[:5])

# c="Big dream"
# print(c[4:])

# d="Wo wohne du"
# print(d[-4:-3])


"""
a="Hello, world"
print(a.upper())

b="sumit Hawlader"
print(b.lower())

c="         Hello , world "
print(c.strip())

d="Sumit hawlader"
print(d.split(" "))

e="Sumit hawlader"
print(e.replace("S","A"))
"""

# a="Hello"
# b="World"
# print(a+b)

# c="Sumit"
# d="hawlader"
# print(c+" "+d)

"""
age=36
txt=f"My name is sumit hawlader. I am {age}"
print(txt)

price=360
txt=f"The products price was {price:.2f} dollars."
print(txt)

txt=f"The field size is {36*25} yards"
print(txt)
"""


# txt="We called us \"Bangali\" "
# print(txt)


"""
class Myclass:
    def __len__(self):
        return 0

myobj=Myclass()
print(bool(myobj))
"""

# def myfunc():
#     return True

# print(myfunc())


# def myfunc():
#     return False

# if myfunc():
#     print("Yes!")
# else:
#     print("No!")

"""
y=3%2
print(y)

x=2//3
print(x)

z=2**3
print(z)

a=2^3
print(a)

b=2|3
print(b)

c=2&3
print(c)

x=~6
print("x:",x)

d=2344657>>3
print(d)

e=2344657<<3
print(e)

print(x:=3)
"""

# num = 5

# x="Weekend" if num>5 else "Workday"
# print(x)

# num =6 
# y="Friday" if num==6 else "Sunday" if num==7 else "Wednesday" if num==5  else "Monday" if num==9 else "Thursday"
# print(y)

"""
x=6
print(1<x<10)
print(1<x and x<10)
"""

# x=["apple","banana"]
# y=["apple","banana"]
# z=x

# print(x is y)
# print(x is z)
# print(y is not z)

"""
fruites={"apple","banana","cherry"}
print("banana" in fruites)

name="sumit hawlader"
print("l" not in name)
print("z" in name)
"""

# This_list=["banana","apple","Orange","apple","banana","orange",2,False]
# print(This_list)
# print(This_list[0])
# print(len(This_list))
# print(type(This_list))
thislist=list(("apple","banana",2,True,"Orange"))
print(thislist)
print(thislist[-2])
print(thislist[2:4])
print(thislist[:4])

x="yea" if "cherry" in thislist else "Donot have"
print(x)



# Will start tomorrow python-change list item

