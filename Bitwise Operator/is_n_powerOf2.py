n = 2**9

if((n & (n-1)) == 0):
    print(f"{n} is power of 2")
else:
    print(f"{n} is not power of 2")