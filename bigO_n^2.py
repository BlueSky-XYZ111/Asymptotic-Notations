def bigO_n2(n):
    iteration = 0

    for i in range(1, n+1):
        for j in range(1, n+1):
            print("*", end = "")
            iteration += 1
        print()
    print(f"for n = {n} Iterations = {iteration}")

bigO_n2(1)
bigO_n2(3)
bigO_n2(5)
bigO_n2(8)

print("When the input is 'n' , the number of iterations is n^2 and the time complexity is O(n^2). ")