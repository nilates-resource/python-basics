Username=("Student")
Password=("student123!")
LogIn=False

UsernameLogın=input("Please enter your username.: ")
PasswordLogın=input("Please enter your password.: ")
if UsernameLogın=="" and PasswordLogın=="":
    print("Please enter your username and password.")
elif UsernameLogın=="":
    print("Username is required.")
elif PasswordLogın=="":
    print("Password is required.")
elif UsernameLogın == Username and PasswordLogın==Password:
    print("Login successful. Welcome, student!")
    LogIn=True
else: 
    print("Incorrect username or password.")

if not LogIn:
    print("You have 2 attempts remaining.")
    UsernameLogın=input("Please enter your username.: ")
    PasswordLogın=input("Please enter your password.: ")
    if UsernameLogın=="" and PasswordLogın=="":
        print("Please enter your username and password.")
    elif UsernameLogın == "":
        print("Username is required.")
    elif PasswordLogın == "":
        print("Password is required.")
    elif UsernameLogın == Username and PasswordLogın == Password:
        print("Login successful. Welcome, student!")
        LogIn = True
    else:
        print("Incorrect username or password.")

if not LogIn:
    print("You have 1 attempt remaining.")
    UsernameLogın = input("Please enter your username.: ")
    PasswordLogın = input("Please enter your password.: ")
    if UsernameLogın == "" and PasswordLogın == "":
        print("Please enter your username and password.")
    elif UsernameLogın == "":
        print("Username is required.")
    elif PasswordLogın == "":
        print("Password is required.")
    elif UsernameLogın == Username and PasswordLogın == Password:
        print("Login successful. Welcome, student!")
        LogIn = True
    else:
        print("Account blocked. Contact the administrator.")

if LogIn:
    choice = input("Would you like to change your password? (yes/no): ")
    if choice=="yes":
        NewPassword=input("Please enter your new password: ")
        if len(NewPassword)<8:
            print("Password must contain at least 8 characters.")
        elif NewPassword==Password:
            print("New password must differ from the current password.")
        elif NewPassword==Username:
            print("Password must differ from the username.")
        else:
            ConfırmNewPassword = input("Confirm your new password: ")
            if ConfırmNewPassword == NewPassword:
                Password = NewPassword
                print("Password changed successfully.")
            else:
                print("Passwords do not match. Password unchanged.")         
    elif choice == "no":
        print("Your password remains unchanged.")
    else:
        print("Invalid option.")
    
