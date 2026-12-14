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

# #Array function
# print(np.zeros((3,3)))
# print(np.ones((2,4)))
# print(np.arange((1,11)))
# print(np.linspace((0,100,5)))


#Indexing and slicing
print(marks[0]) #marks of first student
print(marks[:,1]) #of column 1 / marks of second subject
print(marks[1,2]) # marks of second student's third subject
print(marks[0:2,:])# marks of 1st two students

#basic mathematical operations
print(marks+5)
print( marks *2)
print(marks - 5)
print(marks / 2)

#Aggregation functions
print(marks.sum())
print(marks.mean())
print(marks.min())
print(marks.max())

#Axis operation
print(marks.mean(axis=0)) #subject wise average
print(marks.mean(axis=1)) #Student wise average