import numpy as np

#create one dimensional array
marks=np.array([10,25,56,78,32,])
print(marks)

#create two dimensional array (row column like structure like table)
marks=np.array([
    [15,43,44,75,72],
    [45,35,86,98,12],
    [12,43,54,12,64],
    [78,90,43,16,86]
]
    )

print(marks)

#properties of an array

print(marks.ndim)  #dimensions 
print(marks.shape) #how many elements of row and column is there
print(marks.size) #total elements
print(marks.dtype) #to find out datatype of the array