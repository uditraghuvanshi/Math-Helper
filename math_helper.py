import questionary
username = "Admin"
password = "admin"

# Welcome Text

print('''
====================================
      Welcome To Math Helper
====================================
''')

loginMenu = questionary.select(
     "Want to:",
     choices=["Login","Exit"]
).ask()

while loginMenu == "Exit":
     print("Thanks for Using The Tool 😊")
     break
if loginMenu == "Login":

    # Login Text
    print("\n==== Login ====\n")
    # Input Login Credentials
    inputUsername = input("Username: ")
    inputPassword = input("Password: ")

    # Login Logic

    while True:
        while username != inputUsername or password != inputPassword:
            print("=> Wrong Credentials ❌ Try Again !")
            inputUsername = input("Username: ")
            inputPassword = input("Password: ")
        else:
            print("=> Login Successfull ✅\n")
            break

    # Menu Text
    while True:
        print("==== Menu ====\n")

        # Menu Input 

        Menu = questionary.select(
            "Select an Option: ",
            choices=["Multiplication Table", "Find Square","Find Cube","Even or Odd Identifier","EXIT"]
        ).ask()

        match Menu:
            case "Multiplication Table":
                userInput = int(input("\nEnter a Number: "))
                print("\n=> Printing Table of",userInput,":")
                for i in range(1,11):
                        print(userInput * i)
                        i+1
                print("\n==END==\n")

            case "Find Square":
                userInput = int(input("Enter a Number: "))
                square = userInput*userInput
                print(f"\n=> Square of {userInput} is: {square}")
                print("\n==END==\n")

            case "Find Cube":
                        userInput = int(input("Enter a Number: "))
                        Cube = (userInput*userInput*userInput)
                        print(f"\n=> Cube of {userInput} is: {Cube}")
                        print("\n==END==\n")
        
            case "Even or Odd Identifier":
                  Check_Number = int(input("\nEnter a Number: "))
                  if Check_Number % 2 == 0:
                    print("\n=>",Check_Number,"is an Even Number")
                  else:
                    print("\n=>",Check_Number,"is a Odd Number")
                  print("\n==END==\n")

            case "EXIT":
                  print("Thanks for Using The Tool 😊")
                  break

        continueExit = input("Want to Continue (y or n): ")
        if continueExit == "n":
            print("Thanks for Using The Tool 😊")
            break
        elif continueExit == "y":
            continue
        else:
            print("Invalid Input! ⚠️\n")
            print("Thanks for Using The Tool 😊")
            break