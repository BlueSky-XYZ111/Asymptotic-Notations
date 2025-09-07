def bigO_n(n):
    iteration = 0
    for i in range(1, n+1):
        iteration +=1 
    print(f"When n = {n} Number of iterations = {iteration}")

bigO_n(1)
bigO_n(10)
bigO_n(50)

print("With every 'n' the number of iterations and time taken will increase linearly.")