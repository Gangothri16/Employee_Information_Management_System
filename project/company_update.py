import oracledb as orc
def company_update():

        try:
            cname=(input("Enter the New Company Name : "))
            enum = int(input("Enter Employee Number of which you want to Modify: "))
            conobj = orc.connect("system/Gangothri@localhost/ORCL")
            curobj = conobj.cursor()
            mq="update employee set ecompany=('%s') where eno=(%d)" %(cname,enum)
            curobj.execute(mq)
            conobj.commit()
            if (curobj.rowcount > 0):
                print("\t{} Record Updates in Employee Table--verify".format(curobj.rowcount))
            else:
                print("\tEmployee Number Does Not Exist")
        except orc.DatabaseError as db:
            print(db)



