import numpy as np

productivity = np.array([
    [8, 7, 8, 6, 7, 8, 9, 8, 7, 8],
    [6, 7, 6, 7, 6, 7, 8, 7, 6, 7],   
    [9, 8, 9, 8, 9, 9, 8, 9, 8, 9],
    [5, 6, 5, 6, 5, 6, 6, 5, 6, 5],
    [7, 8, 7, 8, 7, 8, 7, 8, 7, 8],
    [8, 9, 8, 9, 8, 9, 8, 9, 8, 9]
])

# print(productivity[productivity<8])

# working hours between 5 to 7
# print(productivity[(productivity>=5)&( productivity <=7)])

# working hour of first employee

working_first_emp=productivity[:,0]
# print(working_first_emp)
# print(working_first_emp[working_first_emp<8])

last_two_emp=productivity[:,8:10]
# print(last_two_emp)
# print(last_two_emp[last_two_emp<7])

productivity[productivity<8]=0
print(productivity)