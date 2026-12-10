num_of_integers = int(input())
num_list = []

for i in range(num_of_integers):
    num_list.append(int(input()))
    
num_list.sort(reverse=True)

print(num_list)