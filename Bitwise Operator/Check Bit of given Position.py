n = int(input("Enter a no: "))
posi = int(input("Enter position: "))
bit = int(input("Enter bit: "))


if (n & (bit<<posi) !=0):
    print("Bit is one")
else:
    print("Bit is 0")