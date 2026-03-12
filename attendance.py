import numpy as np

# attendance = [
  
#   #m  t  w  h  f
#   [1, 1, 1, 1, 1], # Student 1
#   [1, 0, 1, 1, 1], # Student 2
#   [1, 1, 0, 1, 1], # Student 3
#   [0, 1, 1, 1, 0], # Student 4
#   [1, 1, 1, 0, 1], # Student 5
#   [1, 0, 0, 1, 1], # Student 6
#   [1, 1, 1, 1, 0], # Student 7
#   [0, 1, 1, 0, 1], # Student 8
#   [1, 1, 0, 1, 0], # Student 9
#   [1, 0, 1, 1, 1]  # Student 10
   
# ]

# functions
# sum,max,min,avg
# axis=0 // column
# axis=1 // row

# arr=np.array(attendance)

#update
# arr[9,1]=1
# print(arr)
# row wise sum
# print(np.sum(arr,axis=1))
#column wise sum
# print(np.sum(arr,axis=0))

# function to check an element in array
# count_nonzero

# student_wise_absendese= np.count_nonzero(arr==0,axis=1)
# print(student_wise_absendese)

# day_wise_absentece= np.count_nonzero(arr==0,axis=0)
# print(day_wise_absentece)

# array creation methods
# np.array()
# np.zeros()
# np.ones()
# np.full()

# zeros_array=np.zeros((3,3),dtype="int16")
# print(zeros_array)

# ones_array=np.ones((3,3),dtype="int16")
# print(ones_array)

# five_array=np.full((3,3),5)
# print(five_array)
