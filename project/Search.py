import oracledb as orc
def Search_Employee_Details():
    try:
        eno = int(input("Enter Employee Number You want to search: "))

        conobj = orc.connect("system/Gangothri@localhost/ORCL")
        curobj = conobj.cursor()
        mq = "select * from employee where eno=(%d)" % (eno)
        curobj.execute(mq)

        col = curobj.description
        for i in col:
            print(i[0], end=" ")
        print()
        records = curobj.fetchone()
        for record in records:
            print(record, end=" ")
        print()
    except orc.DatabaseError as db:
        print(db)
