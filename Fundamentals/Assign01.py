try:
    user_input = input("Enter a number: ")
    user_input = int(user_input)
    print("You entered: ", user_input)
except ValueError:
    print("Invalid input. Please enter a number.")