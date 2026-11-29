import numpy as np

print('===========================================')
print('Concept 1: Basic Indexing')
print('===========================================')


#1D array:

a = np.array([10,20,30,40,50])
print(a[0]) #10--> first element
print(a[1]) #20--> Second element
print(a[-1]) #50--> Last element

#2D Array

b = np.array([[10,20,30,40],
              [50,60,70,80]])
print(b[0,0]) # 10  -> row 0, column 0
print(b[1,3]) # 80  -> row 1, column 3
print(b[-1,-1]) # 80 --> last row last column

print(b[0]) #complete first row
print(b[:,1]) #--> all rows column 1



print('===========================================')
print('Concept 2: Slicing')
print('===========================================')

#Format: start:stop:step
#stop value is not included just like range and arange

#1D Array:

a = np.array([10,20,30,40,50,60])
print(a[1:4]) # [20 30 40]  -> index 1, 2, 3
print(a[:3])
print(a[3:])
print(a[::2])
print(a[::-1]) #--> reverse array

#2D Array:

b = np.array([[1,2,3,4],
              [5,6,7,8],
              [9,10,11,12]])

print(b[0:2,1:3])
print(b[:,:2])
print(b[1:,2:])

#Slicing uses start:stop:step with the stop excluded; in NumPy a slice is a view of the original array, not a copy, so use .copy() when an independent array is needed.

print(b[1:,:2])

print('===========================================')
print('Concept 3: Boolean Indexing')
print('===========================================')

#Boolean indexing filters an array using a condition that produces a True/False mask; combine conditions with & and |, each wrapped in parentheses.

# Only elements that pass the condition are printed.

a = np.array([10, 25, 30, 45, 50, 5])
print(a>20) ## [False  True  True  True  True False]

mask = a > 20
print(a[mask]) #[25 30 45 50]

#short form
print(a[a>20]) #[25 30 45 50] --> more used

#we can also use & and | gates

print(a[(a>20) & (a<50)]) #[25 30 45]
print(a[(a<10) | (a>45)]) #[50  5]

b = np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])

print(b[b>5])


print('===========================================')
print('Concept 4: Fancy Indexing')
print('===========================================')

a = np.array([10,20,30,40,50,60])
print(a[[0,2,5]]) # [10 30 60]  -> index 0, 2 and 5
print(a[[4,1,1]]) # order doesn't matter... 


b = np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9],
    [10,11,12]
])
print(b[[0,2]]) # row 0 and row 2
# 2d arrays rows and column both:
print(b[[0,1,2],[0,1,2]]) #[1 5 9] -->(0,0), (1,1), (2,2)
#only columns

print(b[:,[0,2]])

# Fancy indexing selects arbitrary elements by passing lists of indices; with two lists in a 2D array the indices are paired up, and the result is a copy, not a view


print('===========================================')
print('Concept 5: np.where')
print('===========================================')

# np.where(condition) returns the indices where the condition is True, while np.where(condition, x, y) picks x where True and y where False, like a vectorized if-else.


a = np.array([10,25,30,45,50,5])
idx = np.where(a>20)
print(idx)
print(a[idx])

# np.where(condition, value_if_true, value_if_false)

result = np.where(a>20,"Big","Small")
print(result)

b = np.where(a>20,1,0)
print(b)

c = np.array([5,-3,8,-1,2])
print(np.where(c<0,0,c))

#2D Array:

m = np.array([[1,8],
              [6,3]])
print(np.where(m>5))

