message = input()
num_of_shifts = int(input())
amount_of_letters = len(message)

for i in range(1, amount_of_letters + 1, 1):   
    if message[i-1] == " ":
        print(" ", end="")
    elif i <= amount_of_letters:
        ascii_number = ((ord(message[i-1])) - ord("A") + num_of_shifts) % 26 + ord('A')
        print(chr(ascii_number), end='')
