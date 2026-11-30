message = input()
shift1 = int(input())
shift2 = int(input())
shift3 = int(input())
amount_of_letters = len(message)
letter_count = 0

for i in range(1, amount_of_letters + 1, 1):
    char = message[i - 1]
    ascii_number = ord(char)
    
    if char.isalpha() == False:
        print(char, end='')
    else:
        letter_count += 1
        
        if letter_count % 3 == 1:
            shift = shift1
        elif letter_count % 3 == 2:
            shift = shift2
        else:
            shift = shift3
        
        if ascii_number <= ord("Z"):
            new_ascii = (ascii_number - ord('A') + shift) % 26 + ord('A')
        else:
            new_ascii = (ascii_number - ord('a') + shift) % 26 + ord('a')
        
        print(chr(new_ascii), end='')