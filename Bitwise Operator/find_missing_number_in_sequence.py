arr = [1,2,7,6,5,4,3,9]

#+1 to account for missing number
n = len(arr) + 1

#sum of first n natural numbers - sum of array to find missing number.
missing_no =(n * (n + 1)) // 2 - sum(arr)

print(missing_no)