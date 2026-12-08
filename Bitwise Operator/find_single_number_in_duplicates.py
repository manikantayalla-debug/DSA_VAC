arr = [1,2,2,3,4,8,5,3,4,5,1]
#8 is unique

#XOR returns 0 if both bits are same else returns 1

result = 0

for x in arr:
    result ^= x

print(f"Single number in array is {result}")