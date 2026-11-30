#Q.1 Create a class named MenuItem. 
# Write an __init__() method that accepts
# item_id, name, and price. Save all three values as attributes using self.

class MenuItem:
    def __init__(self,item_id,name,price):
        self.item_id=item_id
        self.name=name
        self.price=price

#Q2. Create an object and display its details (4 marks)
# Add a display() method inside MenuItem. 
# Then, below the class, create one object with 
# ID 101, name "Veg Sandwich", and price 50. Call display() using that object.
    def display(self):
        print("Item Id:",self.item_id)
        print("Name:",self.name)
        print("Price:",self.price)
      

#Q3. Getter and setter
# Store the price in self.__price. 
# Write get_price() to return it and set_price(price) to update it.
# Update display() to read the price using the getter. 
# Test by changing the sandwich price from 50 to 60.
    def get_price(self):
        return self.__price

#Q6. Handle an invalid price
# Update set_price(price) to raise ValueError if the price is negative.
# Use the setter inside __init__() so it checks the starting price too. 
# Use try and except to test setting the sandwich price to -10. 
# Print the error and verify that the price is still 60.
    def set_price(self,price):
        if price  < -10:
            raise ValueError ("Enter Appropriate Amount")
        self.__price=price

#Q4. Calculate the order total
#Add a method calculate_total(quantity) that returns price × quantity.
#  If one sandwich costs 60, ordering 3 should return 180.
    def calculate_total(self,quantity):
       return self.price* quantity
MI1=MenuItem(101,"Veg Sandwich",50)
MI1.display()

MI1.set_price(80)
print("Price of the item is",MI1.get_price())
print("Total cost is",MI1.calculate_total(3))


#Q.5 Create a container class
# Create a separate Canteen class that stores MenuItem objects in a list. 
# Write add_item(item) to add an item and show_menu() to call display() for each item. 
# Test it with Veg Sandwich and Lemon Juice.
class Canteen:
    def __init__(self):
     self.MenuItem=[]

    def add_item(self,item):
        self.MenuItem.append(item)

    def display(self):
        print("Added Items",self.add_item)

# Canteen1=Canteen("Lemon Juice")

