from add import insert
from delete import delete
from update import update
from View_All import View_All_Employee_Details
from View_Emp import View_Employee_Detail
from menu import menu
from Search import Search_Employee_Details
while(True):
    menu()
    choice=int(input("Enter Your Choice"))
    match choice:
        case 1:insert()
        case 2:delete()
        case 3:update()
        case 4:View_Employee_Detail()
        case 5:View_All_Employee_Details()
        case 6:Search_Employee_Details()
        case 7:break
        case _:
            print("Invalid Enter Valid Number between(1-6)")
            continue

