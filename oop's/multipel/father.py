class father:
    def __init__(self, name):
        self.name = name
    # def display(self):
    #     print(self.name)


class mother:
    def __init__(self, mname):
        self.mname = mname


class son(father, mother):
    def __init__(self, name, mname, sname):
        father.__init__(self, name)
        mother.__init__(self, mname)

        self.sname = sname

    def disp(self):
        print("Son name : ", self.sname, "\nMother name : ",
              self.mname, "\nFather name : ", self.name)


obj1 = son("VKPatil", "Shobha", "Ullasgouda")

obj1.disp()
