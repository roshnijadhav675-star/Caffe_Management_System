#Caffe_management_system
menu={
    "Pizza":50 ,
    "Burger":40,
    "Coffe":35,
    "frenchfries":100,
    "salad":25,

}
#greet
print("WELCOME TO MY RESTAURANT ,\nHere is my menu")
print("pizza:Rs50")
print("Burger:Rs50")
print("Coffe:Rs50")
print("frenchfries:Rs50")
print("salad:Rs50")

order_total =0 #80+70=150
item_1=input("enter your first item you want to order:")

if item_1 in menu:
    order_total +=menu[item_1]#0+item1=total value
    print(f"your item {item_1} has been added to your order")


else:
    print(f"your order {item_1} is currently unavailable")

another_order =input("Do you want to add other item?(Yes/No)")

if another_order=="Yes":
        item_2=input("enter your second item you want to order:")
        if item_2 in menu:
                order_total +=menu[item_2]
                print(f"item {item_2} has been added to order")
else:
            print("order item is not available")
    
print(f"\nThe total amount of items to pay is {order_total}")        
    
        

    