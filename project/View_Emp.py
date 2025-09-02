import oracledb as orc
def View_Employee_Detail():
    try:
        eno=int(input("Enter Employee Number You want to view: "))

        conobj = orc.connect("system/Gangothri@localhost/ORCL")
        curobj = conobj.cursor()
        mq = "select * from employee where eno=(%d)"%(eno)
        curobj.execute(mq)

        col=curobj.description
        for i in col:
            print(i[0],end=" ")
        print("-"*50)
        records=curobj.fetchone()
        for record in records:
            print(record,end=" ")
        print()
    except orc.DatabaseError as db:
        print(db)

