My_set = [1, 2, 3,]

# find length of set
n = len(My_set)

# Total subsets = 2^n
for i in range(2 ** n):
    subset = []
    for j in range(n):
        #check if jth bit in 11s set
        if 1 & (1 << j):
            subset.append(My_set[j])
        print(subset)