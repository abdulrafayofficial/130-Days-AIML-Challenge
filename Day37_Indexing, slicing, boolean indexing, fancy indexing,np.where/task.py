import numpy as np
np.random.seed(42)
arr = np.random.randint(1,101,(10,10))
print(arr)

# 1. Diagonal of array:

diagonal = arr[[0,1,2,3,4,5,6,7,8,9],[0,1,2,3,4,5,6,7,8,9]]
# print(diagonal) 

#or 

diagonal = np.diag(arr)
print(diagonal)


# 2. Upper Triangle:

print(np.triu(arr))


# 3. Elements > 50:

print(arr[arr>50])

# 4. Every other row:

print(arr[::2])


# 5.last 3 columns of first 3 rows

print(arr[0:3, -3:])

# 6. Row 0,4,9

print(arr[[0,4,9]])

# 7. change elements > 50 to 0 while donot change the other values

print(np.where(arr>50,0,arr))


# 8.last row reverse

print(arr[-1,::-1])