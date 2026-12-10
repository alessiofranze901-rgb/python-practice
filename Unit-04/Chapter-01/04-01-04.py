list_length = int(input())
total_list = []

for i in range(list_length):
    total_list.insert(0, 1)

print(total_list[0:100])
print(f'list length: {list_length}')