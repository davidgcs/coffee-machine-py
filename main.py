from db import *
from service import *

working = True
while working:
    coffe_choice = input("What would you like? (espresso/latte/cappuccino):")
    if coffe_choice == "espresso" or coffe_choice == "latte" or coffe_choice == "cappuccino":
        if has_resources(coffe_choice):
            price = MENU[coffe_choice]['cost']
            print(f"Price: ${price} \nPlease insert coins")
            quarters = int(input("How many quarters?"))
            dimes = int(input("How many dimes?"))
            nickles = int(input("How many nickles?"))
            total_money = round(quarters * 0.25 + dimes * 0.1 + nickles * 0.05, 2)
            if price > total_money:
                print(f"Sorry, balance is: ${total_money} while cost is ${price}. \nNot enough money, returning coins...")
            else:
                print(f"Your change is: ${total_money - price}\nYour coffee will be ready soon... ☕️")
                resources['money'] += price
                for ingredient, value in MENU[coffe_choice]['ingredients'].items():
                    resources[ingredient] -= value
    elif coffe_choice == "off":
        print("Bye, bye!")
        working = False
    elif coffe_choice == "report":
        print(resources)
    else: print("Sorry, that's not a valid choice.")

