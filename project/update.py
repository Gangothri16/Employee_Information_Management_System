import oracledb as orc
from name_update import name_update
from company_update import company_update
from salary_update import salary_update
def update():
    while(True):
        try:
            print("="*50)
            print("What Do You Want to Modify")
            print("=" * 50)
            print("1)Employee Name")
            print("2)Employee Salary")
            print("3)Employee Company")
            print("4)Exit")
            print("=" * 50)
            choice=int(input("Enter the number uh want to Modify: "))
            match(choice):
                case(1):name_update()
                case(2):salary_update()
                case(3):company_update()
                case(4):
                    print("Thanks for using the program You have Logged Out Successfully")
                    break
                case _:
                    print("Invalid choice. Try again.")
                    continue
            ch = input("Do You want to update another records(yes/no): ")
            if (ch.lower() == 'no'):
                print("Thanks for using the program")
                break

        except orc.DatabaseError as db:
            print(db)

