import numpy as np

print('---------------------------------------')
print('RESHAPE')
print('---------------------------------------')
a = np.arange(6)
print(a)
print(a.shape)
#converting into 2D

b = a.reshape(2,3)
print(b)
print(b.shape)

# c = a.reshape(4,2) --> valueError

# reshape changes the shape of an array without changing its data, and the product of the new dimensions must equal the total number of elements.

d = a.reshape(3,-1)
print(d)
print(d.shape)

# Using -1 for one dimension lets NumPy calculate that dimension automatically from the total number of elements.

print('---------------------------------------')
print('FLATTEN AND RAVEL')
print('---------------------------------------')

# flatten converts an array of any shape into a 1D array, reading elements row by row.
# flatten() always returns a copy, while ravel() returns a view when possible, so changing a raveled array can change the original.


b = np.array([[1,2,3],
              [4,5,6]])
f = b.flatten()
print(f)
print(f.shape)

c = np.arange(24).reshape(2,3,4)
print(c.flatten().shape)


print('----')

r = b.ravel()
print(r)

f[0] = 999
print(b) # b is not changed!

r[0] = 999
print(b) # value of b (original array) is changed


print('---------------------------------------')
print('TRANSPOSE')
print('---------------------------------------')

b = np.array([[1,2,3],
              [4,5,6]])

t = b.T # method 1
print(t)
print(t.shape)
print(np.transpose(b)) # method 2 ... both are correct!

# Transpose swaps rows and columns, so a (2, 3) array becomes (3, 2) and element b[i, j] moves to t[j, i]; it has no effect on a 1D array and returns a view of the original.


print('---------------------------------------')
print('VSTACK AND HSTACK')
print('---------------------------------------')

a = np.array([1,2,3])
b = np.array([4,5,6])

v = np.vstack((a,b))
print(v)
print(v.shape)

h = np.hstack((a,b))
print(h)
print(h.shape)

#hstack 2D

m1 = np.array([[1,2],
               [3,4]])

m2 = np.array([[5,6],
               [7,8]])

print(np.hstack((m1,m2)))

print(np.vstack((m1,m2)))

# vstack stacks arrays vertically (adds rows) and requires the same number of columns; hstack stacks them horizontally (adds columns) and requires the same number of rows. Arrays are passed as a tuple.


x = np.array([[1, 2], [3, 4]])      # (2, 2)
y = np.array([[5, 6, 7]])           # (1, 3)
# np.vstack((x, y))                   # ValueError: columns 2 vs 3



print('---------------------------------------')
print('CONCATENATE')
print('---------------------------------------')

import numpy as np

m1 = np.array([[1, 2],
               [3, 4]])
m2 = np.array([[5, 6],
               [7, 8]])

c0 = np.concatenate((m1, m2), axis=0)
print(c0)

print(c0.shape)   # (4, 2)


c1 = np.concatenate((m1, m2), axis=1)
print(c1)

print(c1.shape)   # (2, 4)

# (2, 2) + (2, 2), axis=0  ->  (4, 2)   # rows INCREASE
# (2, 2) + (2, 2), axis=1  ->  (2, 4)   # columns INCREASE

# np.concatenate joins arrays along a chosen axis; only the size along that axis grows, and all other dimensions must match.
# Concatenate needs the same number of dimensions, and all axes except the joining axis must have equal sizes.

print('---------------------------------------')
print('SPLIT')
print('---------------------------------------')


# np.split(a, n) divides an array into n equal parts and returns a list of arrays; it raises an error if the length is not divisible by n.

a = np.arange(12)
print(a)

parts = np.split(a,3)
print(parts)
print(parts[0])
print(parts[1])
print(parts[2])

# parts = np.split(a,5) --> valueError bcz 12 is not divisible by 5

parts = np.split(a,[2,5]) #--> [2,5] are indexes where you want to start a new array
print(parts)

# Passing a list of indices to np.split cuts the array at those positions, producing len(indices) + 1 parts.

print('SPLIT OF 2D ARRAY:')

m = np.arange(12).reshape(3, 4)
print(m)
parts = np.split(m,3,axis=0)
print(parts)


# [array([[0, 1, 2, 3]]), array([[4, 5, 6, 7]]), array([[ 8,  9, 10, 11]])]

parts = np.split(m,2,axis=1)
print(parts)    

parts = np.split(m,[1,3],axis=1)
print(parts)

parts = np.split(m, [1, 3], axis=1)  
print(parts)
print([p.shape for p in parts])       # [(3, 1), (3, 2), (3, 1)]

# In np.split(a, n, axis), the axis chooses the direction of the cut and the size along that axis must be divisible by n; vsplit splits along axis 0 and hsplit along axis 1.