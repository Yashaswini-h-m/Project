class product_test:
    def __init__(self, vName, vGST):
        self.vName = vName
        self.vGST = vGST
        print(f"Vendor - {self.vName} Enrollment is done")

    def billing(self, pName, pCost, pQty):
        self.pName = pName
        self.pCost = pCost
        self.pQty = pQty
        self.total = self.pCost * self.pQty
        self.tax = self.total * self.vGST
        with open('product_info.log', 'a') as wobj:
            wobj.write(f"Vendor:{self.vName}\t GST:{self.vGST}\t Product:{self.pName}\t Cost:{self.pCost}\t Quantity:{self.pQty}\t Total:{self.total}\t Tax:{self.tax}\t ")
            wobj.write(f"Billing date:{time.ctime()}\n")