num_of_integers = int(input())
unsorted_list = []

for i in range(num_of_integers):
    unsorted_list.append(int(input()))

print(f'unsorted list: {unsorted_list}')

sorted_list = sorted(unsorted_list)

print(f'sorted list: {sorted_list}')
