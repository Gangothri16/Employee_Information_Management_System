import oracledb as orc
def insert():
    while(True):
        try:
            conobj=orc.connect("system/Gangothri@localhost/ORCL")
            curobj=conobj.cursor()
            eno=int(input("Enter Employee Number: "))
            ename=input("Enter Employee Name: ")
            esal=float(input("Enter Employee Salary: "))
            ecompany=input("Enter Company Name: ")
            iq="insert into employee values(%d,'%s',%d,'%s')" %(eno,ename,esal,ecompany)
            curobj.execute(iq)
            conobj.commit()
            ch=input("Do You want to isert another records(yes/no): ")
            if(ch.lower()=='no'):
                print("Thanks for using the program")
                break
        except orc.DatabaseError as db:
            print(db)

