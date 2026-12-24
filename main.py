def display_menu():
    print("\n========================================")
    print("  EQUIPMENT AND ASSET CHECKOUT REGISTER")
    print("========================================")
    print("1. Register Asset")
    print("2. Register Person")
    print("3. View All Assets")
    print("4. Issue Asset")
    print("5. Return Asset")
    print("6. Search Asset")
    print("7. Update Maintenance Status")
    print("8. Show Overdue Assets")
    print("9. Exit")
    print("========================================")


def main():
    print("Welcome to Equipment Management System")

    while True:
        display_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print("Register Asset module will be connected.")

        elif choice == "2":
            print("Register Person module will be connected.")

        elif choice == "3":
            print("View Assets module will be connected.")

        elif choice == "4":
            print("Issue Asset module will be connected.")

        elif choice == "5":
            print("Return Asset module will be connected.")

        elif choice == "6":
            print("Search Asset module will be connected.")

        elif choice == "7":
            print("Maintenance module will be connected.")

        elif choice == "8":
            print("Overdue Report module will be connected.")

        elif choice == "9":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
