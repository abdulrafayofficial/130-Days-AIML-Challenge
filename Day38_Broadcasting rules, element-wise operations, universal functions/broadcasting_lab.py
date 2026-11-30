import numpy as np

print('================================================')
print('Element-wise Operations')
print('================================================')


# Element-wise operations apply an operator to corresponding elements of two arrays of the same shape; * multiplies element by element and is not matrix multiplication.

# a[0] matches with b[0], a[1] matches with b[1] and so on....
a = np.array([1,2,3])
b = np.array([10,20,30])

print(a + b)
print(a - b)
print(a * b)
print(b / a)
print(a ** 2)   

# 2d Arrays:

m1 = np.array([[1,2],
               [3,4]])
m2 = np.array([[10,20],
               [30,40]])
print(m1 + m2)
print(m1 * m2)

#comparisons are also included:
print( a > 1)

# arrays should be of same shape, otherwise the compiler will throw value Error.
x = np.array([1,2,3])
y = np.array([4,5])
# print(x + y) --> valueError


print('================================================')
print('Concept 2: Universal Functions (ufuncs)')
print('================================================')

# Universal functions (ufuncs) apply a mathematical operation element-wise across an entire array without explicit Python loops, and they are much faster than looping.

a = np.array([1,4,9,16])
print(np.sqrt(a)) #--> square root
print(np.square(a))
print(np.exp(a))
print(np.log(a))

# For negative numbers:

b = np.array([-5,3,-2,7])
print(np.abs(b)) # [5 3 2 7] --> absolute values

# Rounding Numbers:

c = np.array([1.2,2.5,3.7])
print(np.round(c))
print(np.floor(c))
print(np.ceil(c))

# With 2 Arrays:
x = np.array([1,5,3])
y = np.array([4,2,6])
print(np.maximum(x,y)) #[4 5 6] same x[0] with y[0] and so on....
print(np.minimum(x,y))

# 2D Arrays
m = np.array([[1,4],
              [9,16]])
print(np.sqrt(m))


print('================================================')
print('Row Broadcasting')
print('================================================')


#most simple case
a = np.array([1,2,3])
print(a + 10)

#2D array vs 1D Array

m = np.array([[1,2,3],
              [4,5,6]]) # shape (2,3)
r = np.array([10,20,30]) # shape (3 , )

print(m+r) # here r is added in each row
# When a 1D array is added to a 2D array, it is applied to every row of the 2D array.

bad = np.array([20,40])
# print(m + bad) #--> ValueError:
# If the 1D array's length does not match the number of columns, broadcasting fails with a ValueError.



print('================================================')
print('Column Broadcasting')
print('================================================')

m = np.array([[1,2,3],
              [4,5,6]]) # shape(2,3)--> 2 rows, columns

c = np.array([[10],
              [20]]) # shape(2,1) --> 2 rows , 1 column

print(m + c)
# A column vector of shape (n, 1) is applied to each row separately, with its single value repeated across all columns of that row.

# Column broadcasting fails if the number of rows in the column vector does not match the number of rows in the matrix.following is the example:


bad = np.array([[10],
                [20],
                [30]])
# print(m + bad) # ValueError: operands could not be broadcast together with shapes (2,3) (3,1) 


