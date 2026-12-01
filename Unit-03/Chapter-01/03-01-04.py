number = int(input())

while True:
    print(number)
    number += 1
    
    user_input = input()
    
    if user_input == 'stop':
        print('kill switch activated')
        break