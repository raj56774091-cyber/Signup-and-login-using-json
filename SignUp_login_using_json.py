import json

# Load existing users
try:
    with open("users.json", "r") as file:
        server = json.load(file)
except FileNotFoundError:
    server = {}

def signup():
    while True:
        user_name = input('Create a unique username : ')
        if user_name in server:
            print('\nUsername already exists.\nCreate a new one.')
        else:
            print("Username created successfully.")
            break

    user_password = input('Create a strong password : ')
    server[user_name] = user_password

    # Save to JSON
    with open("users.json", "w") as file:
        json.dump(server, file)

    print({user_name : server[user_name]})

    print('\nYour data recorded successfully')

def login():
    while True:
        user_name = input('Enter your username : ')
        if user_name in server:
            print('Username found successfully.')
            break
        else:
            print('\nUsername not found.\nTry again.')

    while True:
        user_password = input('Enter your password : ')
        if user_password == server[user_name]:
            print('You logged in successfully.')
            break
        else:
            print("Wrong password.\nTry again.")

while True:
    user = input("Enter 'login' for Login\nEnter 'signup' for Signup\nEnter 'stop' for Stop : ").lower().strip()
    if user == 'login':
        login()
    elif user == 'signup':
        signup()
    elif user == 'stop':
        print("You left")
        break
    else:
        print('Wrong input.\nTry again.')
