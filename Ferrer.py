class Snack:
    def __init__(self,name,company,date_exp,cost,weight):
        self.name = name
        self.company = company
        self.date_exp = date_exp
        self.cost = cost
        self.weight = weight
    def __str__(self):
        return f"{self.name} by {self.company}: ₱{self.cost}"
