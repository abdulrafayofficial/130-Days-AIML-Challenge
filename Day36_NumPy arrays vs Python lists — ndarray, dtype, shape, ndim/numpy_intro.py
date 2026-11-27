import numpy as np
'''
# Numpy - ndarray
    # ndarray stands for N-dimensional Array

# Allows us to store and manipulate large amount of data efficiently.
# All elements in an ndarray must be of same type making it a homogeneous array

arr1 = np.array([1,2,3,4,5])
arr2 = np.array([[1,2,3],[4,5,6]])
arr3 = np.array([[1,2],[3,4],[5,6],[7,8]])

print(arr1)
print(arr2)
print(arr3)


# Attributes of ndarray....
# 1.ndarray.shape --> Returns a tuple representing the shape (dimensions) of the array.

arr = np.array([[1,2,3],[4,5,6]])
print("Shape: ",arr.shape)
print("Dimensions: ",arr.ndim)
print("Size: ",arr.size)
print("DataType: ",arr.dtype)
print("Item Size: ",arr.itemsize)

'''
# ------------------------------------------------------------------------------

arr = np.array([1,2,3,4,5])
print(arr)
print(type(arr))

lst = [1,2,'hello',34.5,True] # list can have different data types
arr = np.array([1,2,3]) # Array have the same data types. They are homogenous
mixed_arr = np.array([1,2,'h',2.3])
print(mixed_arr) # converts all the elements in one common type


a = np.array([1,2,3]) # 1D array
b = np.array([[1,2,3],[4,5,6]]) #2D Array(matrix)


# ------------------------------------------------------------------------------

# Numpy Arrays VS Python Lists

lst = [1,2,3]
arr = np.array([1,2,3])

print(lst * 2) #[1, 2, 3, 1, 2, 3] list repeat
print(arr * 2) # Every element multiplied by 2!

# Adding 2 lists

print([1,2,3,4] + [5,6,7,8])
print(np.array([1,2,3]) + np.array([4,5,6]))

#For list we use list comprehension(loop) while with arrays we simply do arr*2
double = [x * 2 for x in lst]
print(double)

d = [2,3,4]
print(np.array(d) + 5)
print(np.array(d) ** 2)

# ------------------------------------------------------------------------------
# dtype (data types in NumPy)

a = np.array([1,2,4])
print(a.dtype)

b = np.array([1.1,2.1,3.5])
print(b.dtype)

c = np.array(['a','b'])
print(c.dtype)

x = np.array([1,2,3],dtype=np.float32)
print(x)

#Changing dtype....

y = np.array([1.7,3.9,4.5])
z = y.astype(int)
print(z)

# ------------------------------------------------------------------------------

        #Shape:

    #Shape tells us that how many rows and how many columns are there in an array.

a = np.array([5,4,32,2])
print(a.shape) # (4,) --> 1D, 4 elements

b = np.array([[5,4,3,2],
              [9,8,7,6]])
print(b.shape) #(2, 4) --> 2 rows 4 columns

c = np.array([[[1,2],[3,4]],
              [[5,6],[7,8]]])
print(c.shape)

# To read the shape, count the items at each nesting level from the outermost bracket inward: (number of blocks, rows per block, columns per row).

# ------------------------------------------------------------------------------

    # ndim

# counting of array's dimenstions

a = np.array([1,2,3])
print(a.ndim) #1D

b = np.array([[1,2,3],[4,5,6]])
print(b.ndim) #2D

c = np.array([
    [[1,2,3],[4,4,8],[98,4,3]],
    [[2,1,4],[6,4,5],[8,8,6]]
])
print(c.ndim) #3D

# ------------------------------------------------------------------------------

    # WAYS OF CREATING NUMPY ARRAYS

# 1.np.array()

a = np.array([1,2,3])
print(a)

# 2. np.zeros()

z = np.zeros(5)
print(z)

z2 = np.zeros((2,3))
print(z2)

# 3. np.ones()
o = np.ones((3,2))
print(o)


# 4. np.arange()

a = np.arange(5)
print(a)

b = np.arange(2,10,2) # (start,stop,step) --> stop value is not included just like python range function
print(b)

# 5. np.linspace()

l = np.linspace(0,1,5) #(start,stop,num)
print(l)
# ending value is included
# make equal points from starting point to ending point


# np.arange(start, stop, step) generates values using a step size and excludes the stop value; np.linspace(start, stop, num) generates a fixed number of evenly spaced points and includes the stop value.

# ------------------------------------------------------------------------------

import sys
lst = list(range(1000))
print(sys.getsizeof(lst)) #only size of list container not individual elements

total = sys.getsizeof(lst) +sum(sys.getsizeof(x) for x in lst)
print(total) # Memory of total list

arr = np.arange(1000)
print(arr.nbytes) # total bytes of data (elements x itemsize)
print(arr.itemsize) # every element size

# ------------------------------------------------------------------------------

    # List vs NumPy speed test:

import timeit
size = 1_000_000

lst = list(range(size))
arr = np.arange(size)
lst_time = timeit.timeit(lambda: [ x * 2 for x in lst], number=10)
numpy_time = timeit.timeit(lambda: arr * 2, number=10)

print("List :",lst_time)
print("NumPy",numpy_time)
print("NumPy is",round(lst_time/numpy_time), "times faster")
