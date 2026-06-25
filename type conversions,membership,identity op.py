#Type conversions
#int to int
a=int(12)
print(a)
print(int)

#int to float
b=float(10)
print(b)
print(type(b))

#int to string
c=str(20)
print(c)
print(type(c))

#int to complex
d=complex(30)
print(d)
print(type(d))

#float to float
a=float(12.5)
print(a)
print(type(a))

#float to int
b=int(40.5)
print(b)

#float to string
c=str(19.4)
print(c)
print(type(c))

#float to complex
d=complex(44.5)
print(type(d))

#string to string
d=str("18")
print(d)
print(type(d))

#string to int
a=int("60")
print(a)
print(type(a))

#string to float
b=float("14")
print(b)
print(type(b))

#string to complex
c=complex("12")
print(c)
print(type(c))

#complex to complex
a=3+4j
print(a)
print(type(a))

#complex to int
b=3+4j
print(int(b.real))
print(type(b))

#complex to float
c=3+4j
print(float(c.real))
print(type(c))

#complex to string
d=3+5j
print(str(d.real))
print(type(d))

#membership operators
list1=[10,20,30,40]
print(20 in list1)       
print(50 in list1)       
print(50 not in list1)
#Identity operators
a=[1,2,3]
b=a
c=[1,2,3]
print(a is b)   
print(a is c)      
print(a is not c)  
