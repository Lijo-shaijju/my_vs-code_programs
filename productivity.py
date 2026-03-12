
import numpy as np

productivity = np.array([
    [8, 7, 8, 6, 7, 8, 9, 8, 7, 8],
    [6, 7, 6, 7, 6, 7, 8, 7, 6, 7],   # row = employes column = days
    [9, 8, 9, 8, 9, 9, 8, 9, 8, 9],
    [5, 6, 5, 6, 5, 6, 6, 5, 6, 5],
    [7, 8, 7, 8, 7, 8, 7, 8, 7, 8],
    [8, 9, 8, 9, 8, 9, 8, 9, 8, 9]
])


# 1. Calculate the total number of hours worked by each employee over 10 days.
print(np.sum(productivity,axis=1))
# 2. Calculate the total work hours for each day across all employees.
print(np.sum(productivity,axis=0))
# 3. Find the average working hours per employee.
print(np.average(productivity,axis=1))
# 4. Find the average working hours per day.
print(np.average(productivity,axis=0))
# 5. Identify the employee index who worked the maximum total hours.
max_tot_hour=np.max(productivity,axis=1)
print(np.argmax(max_tot_hour))
# 6. Identify the employee index who worked the minimum total hours.
min_tot_hour=np.min(productivity,axis=1)
print(np.argmin(min_tot_hour))
# 7. Find the day index with the highest total working hours.
highest_tot_day=np.sum(productivity,axis=0)
print(np.argmax(highest_tot_day))
# 8. Identify employees who are overworked if average hours exceed 8 per day.

# 9. Calculate the difference between the most productive and least productive employee.