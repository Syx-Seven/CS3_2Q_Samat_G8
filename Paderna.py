class Canteen:
    def __init__(self):
        self.items = []
    def add_item(self,item):
        self.items.append(item)
    def get_by_attr(self):
        print("0 - Item Name")
        print("1 - Manufacturer Company")
        print("2 - Date of Expiration (MM/DD/YYYY)")
        print("3 - Item Price ")
        print("4 - Item Weight ")
        attr = input("Search by what attribute? (0-4) ")
        value = input(f"Search value: ")
        matching = []
        for item in self.items:
            if attr == "0":
                if item.name.lower() == value.lower():
                    matching.append(item)
            elif attr == "1":
                if item.company.lower() == value.lower():
                    matching.append(item)
            elif attr == "2":
                if item.date_prod.lower() == value.lower():
                    matching.append(item)
            elif attr == "3":
                if item.date_exp.lower() == value.lower():
                    matching.append(item)
            elif attr == "4":
                if item.cost == value:
                    matching.append(item)
        if attr not in ["0","1","2","3","4"]:
            print("Invalid Attribute.")
        if matching:
            for item in matching:
                print(item)
        else:
            print("Item not found")
        return matching
       
    def get_all(self):
        if not self.items:
            print("No items in the Canteen.")
        else:
            for item in self.items:
                print(item)
    def remove_by_attr(self):
        print("0 - Item Name")
        print("1 - Manufacturer Company")
        print("2 - Date of Expiration (MM/DD/YYYY)")
        print("3 - Item Price")
        print("4 - Item Weight ")
        attr2 = input("Remove by what attribute? (0-4) ")
        value = input(f"Enter value: ")
        rmatch = []
        for item in self.items:
            if attr2 == "0":
                if item.name.lower() == value.lower():
                    rmatch.append(item)
            elif attr2 == "1":
                if item.company.lower() == value.lower():
                    rmatch.append(item)
            elif attr2 == "2":
                if item.date_exp.lower() == value.lower():
                    rmatch.append(item)
            elif attr2 == "3":
                if item.cost == value:
                    rmatch.append(item)
            elif attr2 == "4":
                if item.volume == value:
                    rmatch.append(item)
                elif item.weight == value:
                    rmatch.append(item)
        if attr2 not in ["0","1","2","3","4"]:
            print("Invalid Attribute.")
            return self.items
        if not rmatch:
            print("No matching items found.")
            return self.items
        for item in rmatch:
            print(item)
        conf = input(f"Are you sure you want to delete these items?").lower()
        if conf == "yes":
            print("Items Removed.")
            for item in rmatch:
                self.items.remove(item)
        else:
            print("Cancelled.")
            rmatch = []
        return self.items
    def count(self):
        return len(self.items)
