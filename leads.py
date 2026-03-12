import numpy as np

                # s  m    t  w   th
leads=np.array([[12, 18, 10, 15, 5],   # facebook
                [20, 25, 22, 18, 8],   # insta
                [18, 30, 25, 22, 10],  # youtube
                [25, 28, 30, 26, 12],  # refferal
                [30, 35, 28, 32, 15],  # walkin
                [40, 45, 38, 40, 20],  # reddit
                [35, 50, 42, 45, 25]   # camp
    
])


# task 1: total leads generated each day

print(np.sum(leads,axis=0))

# task 2: total leads from each source in 7 days 

print(np.sum(leads,axis=1))

# highest in every one day
day_wise_tot= np.sum(leads,axis=0)

# task 3: highest lead day

print(np.argmax(day_wise_tot))

# task 4: average leads per source

print(np.average(leads,axis=1))

# task 5 : average leads per days

print(np.average(leads,axis=0))

# task 6 : highest lead source
lead_sum_source = np.sum(leads,axis=1)
print(np.argmax(lead_sum_source))