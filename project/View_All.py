import oracledb as orc
def View_All_Employee_Details():
    try:
        conobj = orc.connect("system/Gangothri@localhost/ORCL")
        curobj = conobj.cursor()
        mq = "select * from employee "
        curobj.execute(mq)
        col = curobj.description
        for i in col:
            print(i[0], end=" ")
        print()
        records = curobj.fetchall()
        for record in records:
            print(record)
        print()
    except orc.DatabaseError as db:
        print(db)
