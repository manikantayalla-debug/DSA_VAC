n = int(input("Enter a no: "))
posi = int(input("Enter position: "))
bit = int(input("Enter bit: "))

if(bit == 1):
    n = n | (bit<<posi)
else:
    # n = n & (~(1 << posi))
    n = n ^ (1<<posi)

print(n)
