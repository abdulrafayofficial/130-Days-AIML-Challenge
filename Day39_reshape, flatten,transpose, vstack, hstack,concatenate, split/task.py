import numpy as np

print('PART_1: RESHAPING (1D TO 3D)')
arr = np.arange(24).reshape(2,3,4)
print(arr)
f = arr.flatten()
print(f)
print(f.shape)
print(f.reshape(4,-1))

print('PART_2: STACK 3 ARRAYS')

a = np.array([1,2,3])
b = np.array([4,5,6])
c = np.array([7,8,9])

v = np.vstack((a,b,c))
print(v)
print(v.shape)

h = np.hstack((a,b,c))
print(h)
print(h.shape)

con = np.concatenate((a.reshape(1,3),b.reshape(1,3),c.reshape(1,3)),axis=0)
print(con)
print(con.shape)


print('PART_3:Split 12-column array')

m = np.arange(48).reshape(4,12)
print(m)
s = np.split(m,3,axis=1)
print(s)
print([p.shape for p in s])


sp = np.split(m,[2,5],axis=1)
print([p.shape for p in sp])


print(m.T)