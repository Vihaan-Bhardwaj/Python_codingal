def formula(n):
    total = n*(n+1)//2
    steps = 1
    return total, steps

def loop(n):
    total = 0
    steps = 0
    for i in range(1, n+1):
        total += i
        steps += 1
    return total, steps

def looploop(n):
    total = 0
    steps = 0
    for student in range(1, n+1):
        for point in range(1, student + 1):
            total = total + 1
            steps += 1
    return total,steps

n = int(input("How many students were in the contest? "))
print("contest with n =" ,n, "students (student k earns k points)")
total, steps = formula(n)
print("Formula:             \ntotal:", total,"steps: ",steps)
total, steps = loop(n)
print("Loop:             \ntotal:", total,"steps: ",steps)
total,steps = looploop(n)
print("Looploop:             \ntotal:", total,"steps: ",steps)
print()
print("Same total different steps.")