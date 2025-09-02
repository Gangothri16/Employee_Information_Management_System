import oracledb as orc
def delete():
    while(True):
        try:
            conobj=orc.connect("system/Gangothri@localhost/ORCL")
            curobj=conobj.cursor()
            eno=int(input("Enter Employee Number: "))
            iq="delete from employee where eno=(%d)"%(eno)
            curobj.execute(iq)
            conobj.commit()
            print("="*50)
            print("Record Deleted Successfully")
            print("=" * 50)
            ch=input("Do You want to delete another records(yes/no): ")
            if(ch.lower()=='no'):
                print("Thanks for using the program")
                break
        except orc.DatabaseError as db:
            print(db)
