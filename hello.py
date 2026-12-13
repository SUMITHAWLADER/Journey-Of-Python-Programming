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
# thislist=list(("apple","banana",2,True,"Orange"))
# print(thislist)
# print(thislist[-2])
# print(thislist[2:4])
# print(thislist[:4])

# x="yea" if "cherry" in thislist else "Donot have"
# print(x)


"""
thelist=["apple","banana","orange","mango","kiwi"]
thelist[1]="Cherry"
print(thelist)
thelist[1:3]=["watermelon","kiwi"]
print(thelist)
thelist[1:2]=["mango","apple"]
print(thelist)
thelist[1:3]=["kiwi"]
print(thelist)
the_new_list=["apple","banana","cherry"]
the_new_list.insert(2,"watermelon")
print(the_new_list)
the_new_list.append("malta")
print(the_new_list)
tropical=["pineapple","papaya","mango"]
the_new_list.extend(tropical)
print(the_new_list)
this_tuple=("coconut","jackfruit")
the_new_list.extend(this_tuple)
print(the_new_list)
"""

# the_list_fruit=["apple","banana","cherry","banana","mango","blueberry","apple"]
# the_list_fruit.remove("banana")
# print(the_list_fruit)

# the_list_fruit.pop(1)
# print(the_list_fruit)

# the_list_fruit.pop()
# print(the_list_fruit)

# del the_list_fruit[0]
# print(the_list_fruit)

# the_list_fruit.clear()
# print(the_list_fruit)

# del the_list_fruit

"""
this_list=["apple","banana","orange"]
for x in this_list:
 print(x)
print("\n")
for i in range(len(this_list)):
  print(this_list[i])


fruit_list=["pineapple","coconut","mango"]
i=0
while(i<len(fruit_list)):
  print(fruit_list[i])
  i+=1

[print(x) for x in fruit_list]
"""

# fruit1=["mango","orange","banana","apple"]
# newlist1=[]

# for x in fruit1:
#     if "p" in x:
#         newlist1.append(x)

# print(newlist1)
# print("\n")
# fruit=["mango","orange","banana"]
# newlist=[]

# newlist=[x for x in fruit if "b" in x]
# print(newlist)

# newlist=[x for x in fruit if x!="apple"]
# print(newlist)

"""
newlist=[x for x in range(10)]
print(newlist)

newlist=[x for x in range(10) if x<5]
print(newlist)

fruit=["Orange","mango","apple","banana"]
# newlist=[x.upper() for x in fruit]
# print(newlist)

# newlist=["hello" for x in fruit]
# print(newlist)

newlist=[x if x!="banana" else "orange" for x in fruit]
print(newlist)
"""

# thislist=["orange","mango","banana","apple"]
# thislist.sort()
# print(thislist)
# print("\n")
# thislist.sort(reverse=True)
# print(thislist)
# print("\n")
# this_num_list=[1,20,32,2,59,100,51,32]
# this_num_list.sort()
# print(this_num_list)
# print("\n")
# this_num_list.sort(reverse=True)
# print(this_num_list)

"""
def myfunc(n):
    return abs(n-50)

thislist=[1,59,12,65,92,45,10,77,65]
thislist.sort(key=myfunc)
print(thislist)

this_list=["orange","Mango","banana","apple","Jackfruit"]
this_list.sort()
print(this_list)
print("\n")
this_list.sort(key=str.lower)
print(this_list)
print("\n")
this_list.reverse()
print(this_list)
"""

# thislist=["banana","apple","orange","coconut"]
# mylist=thislist.copy()
# print(mylist)
# thislist[1]="banana"
# print(thislist)
# print(mylist)


# thislist=["banana","apple","orange","coconut"]
# mylist=list(thislist)
# print(mylist)
# my_list=thislist[:]
# print(my_list)

"""
list1=["sumit","suchak","karan","rohit"]
list2=[1,2,3,5,6]
list3=list1+list2
print(list3)


list_1=["sumit","suchak","karan","rohit"]
list_2=[1,2,3,5,6]
"""
# for x in list_1:
#     list_2.append(x)

# print(list_2)
"""
print("\n")
list_1.extend(list_2)
print(list_1)
"""

# this_list=("apple","banana","orange","apple","cherry")
# print(this_list)

# thislist="apple","banana","orange","orange"
# print(thislist)
# print(len(thislist))

# thislist1=("apple",)
# print(type(thislist))

# thislist2=("apple")
# print(type(thislist2))

# thistuple=()
# print(type(thistuple))

# tuple1=(True,False,True)
# tuple2=(1,3,4,6)
# tuple3=(True,"sumit",7)

# print(type(tuple3))

# thistuple1=tuple(("apple","banana","cherry"))
# print(thistuple1)
# print("\n")

# this_tuple=("apple","banana","cherry","apple","banana","cherry","Orange")
# print(this_tuple[2])
# print(this_tuple[2:5])
# print(this_tuple[-4:-1])
# print(this_tuple[:3])
# print("\n")
# if "apple" in this_tuple:
#     print("Yes, apple in the list")

"""
this_tuple="apple","banana","orange","kiwi"
x=list(this_tuple)
x[1]="cherry"
this_tuple=tuple(x)
print(this_tuple)

x.append("coconut")
this_tuple1=tuple(x)
print(this_tuple1)

x.remove("orange")
this_tuple2=tuple(x)
print(this_tuple2)

thistuple="apple","orange","banana"
y=("papaya",)
thistuple+=y
print(thistuple)

del thistuple
print(thistuple)
"""

# fruits=("apple","banana","cherry")
# (green,white,red)=fruits
# print(green)
# print(white)
# print(red)

# fruits=("apple","banana","cherry","pineapple","papaya")
# (green,white,*red)=fruits
# print(green)
# print(red)


# fruits=("apple","banana","cherry","pineapple","orange")
# (green,*red,white)=fruits
# print(red)
# print(white)

"""
this_tuple=("apple","banana","orange")
for x in this_tuple:
    print(x)
print("\n")
for i in range(len(this_tuple)):
    print(this_tuple[i])
print("\n")

i=0
while(i<len(this_tuple)):
    print(this_tuple[i])
    i=i+1
"""

# tuple1=("a","b","c")
# tuple2=(1,2,3)
# tuple3=tuple1+tuple2
# print(tuple3)
# print("\n")

# mytuple=2*tuple1
# print(mytuple)
# print("\n")

# x=mytuple.count("a")
# print(x)
# print("\n")

# y=mytuple.index("b")
# print(y)


"""
this_set={"apple","banana","cherry"}
print(this_set)
print(len(this_set))
print(type(this_set))

this_set={"apple","banana","cherry","apple"}
print(this_set)

this_set={"apple","banana","cherry",True,0,False,1}
print(this_set)

this_set=set(("apple","banana","cherry"))
print(this_set)
"""

# thisset={"apple","banana","cherry"}
# for x in thisset:
#     print(x)

# print("banana" in thisset)
# print("apple" not in thisset)


"""
thisset={"apple","banana","cherry"}
thisset.add("coconut")
print(thisset)

tropical={"pineapple","mango"}
thisset.update(tropical)
print(thisset)

thislist=["papaya","banana"]
thisset.update(thislist)
print(thisset)
"""

# next day start from remove set items
