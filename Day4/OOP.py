def f1():
    print('Hello')
    print(type(f1))


class box:
    def f1(self):
        print("Hello")


class box:
    def f1(self):
        print("self=", self)


class product:
    pcost = 100.0

    def f1(self, pc):
        print("B:", self.pcost)
        self.pcost = pc
        obj1 = product()
        print("A:", obj1.pcost)
        obj1.f1(500)
        print("C:", obj1.pcost)


if __name__ == "__main__":
    f1()

    obj1 = box()
    obj1.f1()

    obj2 = box()
    print("obj2=", obj2)
    obj2.f1()

    obj1 = product()
    obj1.f1(500)
