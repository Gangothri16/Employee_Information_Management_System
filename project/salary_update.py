import oracledb as orc
def salary_update():

    try:
        salary=int(input("Enter the New Salary : "))
        enum = int(input("Enter Employee Number of which you want to Modify: "))
        conobj = orc.connect("system/Gangothri@localhost/ORCL")
        curobj = conobj.cursor()
        mq="update employee set esal=(%d) where eno=(%d)" %(salary,enum)
        curobj.execute(mq)
        conobj.commit()
        if (curobj.rowcount > 0):
            print("\t{} Record Updates in Employee Table--verify".format(curobj.rowcount))
        else:
            print("\tEmployee Number Does Not Exist")
    except orc.DatabaseError as db:
        print(db)


