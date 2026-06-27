def add_contact():

    name  = input("ENTER THE NAME OF THE CONTACT")
    cont  = input("ENTER THE MOBILE NUMBER OF THE CONTACT")

    with open("conatct.txt","a") as file:
        print("CONTACT IS SUCCCEFULLY SAVED") 

def view_contact():


    try:
        with open("conatct.txt","r") as file:
            print("\n---------CONTACT RECORD-------------")
            for line in file:
                name,cont = line.strip().split(",")
                print(f"Name: {name}, Contact: {cont}")
    except FileNotFoundError:
        print("CONTACT NOT FOUND")

while True:
    print("\n1.Add Contact " 
          "2.View Contact " /
          "3.Exit ")
    choice = input("Enter Your Choice")

    if choice == "1":
        add_contact()

    elif choice == "2":
        view_contact()

    elif choice == "3":
        print("--------EXITED SUCCESFULLY-----------------")
        break

    else:
        print("INVALID CHOICE")





    





