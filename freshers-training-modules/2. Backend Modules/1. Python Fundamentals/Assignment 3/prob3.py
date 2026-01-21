user_input = input("Enter the string: ")

user_list = user_input.split()

for i in user_list:
    print(f"{i.upper()}")