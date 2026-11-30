number = int(input())

for i in range(1, number + 1):
    for j in range(1, number + 1):
        if j < number:
            print(i * j, end=' ')
        else:
            print(i * j)