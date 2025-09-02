import oracledb as orc
def name_update():

        try:
            name=input("Enter the New name : ")
            enum = int(input("Enter Employee Number of which you want to Modify: "))
            conobj = orc.connect("system/Gangothri@localhost/ORCL")
            curobj = conobj.cursor()
            mq="update employee set ename=('%s') where eno=(%d)" %(name,enum)
            curobj.execute(mq)
            conobj.commit()
            if (curobj.rowcount > 0):
                print("\t{} Record Updates in Employee Table--verify".format(curobj.rowcount))
            else:
                print("\tEmployee Number Does Not Exist")
        except orc.DatabaseError as db:
            print(db)


