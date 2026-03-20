class vehicle:
    def __init__(self,brand,price,color):
        self.brand=brand
        self.price=price
        self.color=color
        
    def displayBrand(self):
        print("Brand name is: ",self.brand)
        
     
obj=vehicle("Audi",400000,"white")
obj.displayBrand()
