#library and method to fetch a val in addr
import ctypes
from ctypes import py_object

a = "hello"
b = "hello"


#id returns the address of the variable
addr = id(a)

#String pooling example
print(id(a))
print(id(b))

a+="world"
print(id(a))

#String pooling example
# c = " ".join([a,"world"])
# print(id(c))


#fetching data stored at an address
print(f"Values stored in address1 is {ctypes.cast(addr,py_object).value}")


#ord returns ascii value of a character
print(ord('a'))

#chr returns a character of the given ascii value
print(chr(97))