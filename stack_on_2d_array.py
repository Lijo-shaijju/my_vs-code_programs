import numpy as np

two_dim_arr1=[
    [1,2],
    [3,4]
]

two_dim_arr2=[
    [10,20],
    [30,40]
]

v_stack_array=np.vstack((two_dim_arr1,two_dim_arr2))
print(v_stack_array)

h_stack_array=np.hstack((two_dim_arr1,two_dim_arr2))
print(h_stack_array)
