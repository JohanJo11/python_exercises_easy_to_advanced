welcome_text = "Welcome to the Login / SignUp System!"
print(welcome_text)
create_account = "\n Create your account"
print(create_account)


username = input("Input username: ")
password = input("Input password: ")

if username and password:
    print("user ",username, " created successfully")

print("\nLogin now")

username2 = input("Input username: ")
password2 = input("Input password: ")

if username2 == username and password2 == password:
        print("Hello ", username2)
elif username2 != username or password2 != password:
      print("Invalid username or password...Try again!")
      username2 = input("Input username: ")
      password2 = input("Input password: ")
      print("Hello ", username2)


    


