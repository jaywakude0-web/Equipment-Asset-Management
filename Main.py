from equipment import add_equipment, view_equipment
from search import search_equipment
from issue_return import issue_equipment, return_equipment
from testing import test_equipment


def main():

    while True:

        print("\n================================")
        print(" EQUIPMENT AND ASSET MANAGEMENT")
        print("================================")

        print("1. Add Equipment")
        print("2. View Equipment")
        print("3. Search Equipment")
        print("4. Issue Equipment")
        print("5. Return Equipment")
        print("6. Testing")
        print("7. Exit")

        choice = input("\nEnter Your Choice: ")

        if choice == "1":
            add_equipment()

        elif choice == "2":
            view_equipment()

        elif choice == "3":
            search_equipment()

        elif choice == "4":
            issue_equipment()

        elif choice == "5":
            return_equipment()

        elif choice == "6":
            test_equipment()

        elif choice == "7":
            print("Project Completed!")
            break

        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    main()￼Enter
