import numpy as np
np.random.seed(42)

data = np.random.randint(10,100,(5,3))
print(data)

col_min = data.min(axis=0)
# axis=0 computes the result down the rows, giving one value per column.
print('Col_min: ',col_min)

col_max = data.max(axis=0)
print('Col_max: ',col_max)

# normalized = (x - min)/ (max - min) --> formula

normalized = (data - col_min) / (col_max - col_min)
print(normalized)
print('data shape: ', data.shape)
print('Col_min shape: ', col_min.shape)
print('Col_max shape: ', col_max.shape)
print('Normalized shape: ', normalized.shape)

# Subtracting the per-column minimum and dividing by the per-column range uses broadcasting, because a (5, 3) array and a (3,) array are compatible.

# After min-max normalization, each column's minimum should be 0 and maximum should be 1, which verifies the result.

print(normalized.min(axis= 0))
print(normalized.max(axis= 0))

print()
print('ADDING ROW COLUMN VECTORS:')
matrix = np.arange(6).reshape(2,3)
row_vector = np.array([10,20,30])
col_vector = np.array([[100],[200]])
print(matrix.shape)
print(row_vector.shape)
print(col_vector.shape)

print(matrix + row_vector)
print(matrix + col_vector)

# A (3,) row vector is added to every row of a (2, 3) matrix, and a (2, 1) column vector adds its first value to every element of row 0 and its second value to every element of row 1.
print()
print('DISTANCE MATRIX')

point = np.array([1,4,9])
col = point.reshape(3,1)
row = point.reshape(1,3)
print(col)
print(row)

diff = col - row
# print(diff)
print(diff.shape)
dist = np.abs(diff)
print(dist)

# A (3,) row vector is added to every row of a (2, 3) matrix, and a (2, 1) column vector adds its first value to every element of row 0 and its second value to every element of row 1.

print()
print('DISTANCE OF 2D POINTS')

pts = np.array([[0,0],
                [3,4],
                [6,8]])
# distance = sqrt((x1 - x2)² + (y1 - y2)²)

a = pts[:,np.newaxis,:]
b = pts[np.newaxis,:,:]
print(a.shape)
print(b.shape)

diff = a - b
print(diff.shape)
print(diff)

sq = diff ** 2
print(sq.shape)

sq_sum = sq.sum(axis=-1)
print(sq_sum.shape)
print(sq_sum)

dist = np.sqrt(sq_sum)
print(dist)

