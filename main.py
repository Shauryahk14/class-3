#datatypes in python
a = 1
print("\ntype of a is:",type(a))
j = 9.8
print("\ntype of j is:",type(j))
e = "idk"
print("\ntype of e is:",type(e))
c = True
print("\ntype of c is:",type(c))

#type casting
a1 = str(a)
print("\ntype of a1 is:",type(a1))
j1 = int(j)
print("\ntype of j1 is:",type(j1))

#reverse a string
g = str(input("enter any word:"))
reversed_word=g[::-1]
print("\n the reversed word is:",reversed_word)

#concatenation(joining two variables)
name = input("enter your name")
last_name = input("enter your last name")
print(name + last_name)