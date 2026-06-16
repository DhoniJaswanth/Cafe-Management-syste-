#define the menu of restaurant

menu = {
    'pizza' :40,
    'pasta' :50,
    'Burger':60,
    'Salad' :70,
    'Coffee' :80,
}

#Greet

print("Welcome to PYTHON Resturant")
print("pizza: Rs40\npasta: Rs50\nBurger:Rs60\nSalad:Rs70\nCoffee:Rs80")

order_total = 0
#80 + 70 =150

item_1 = input("Enter the name of item you want t0 order = ")
if item_1 in menu:
    order_total += menu[item_1]
    print(f"your item {item_1} has been added to your order")

else:
    print(f"Ordered item {item_1} id not avaialable yet!")

another_order = input("Do you want to add another item? (yes/no) =")

if another_order == "yes":
    item_2 = input("Enter your name of the second item =")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"your item {item_2} has added to order")

    else:
        print(f"ordered item {item_2} it not avaialable!")

print(f"The total amount of your items to pay {order_total}")

