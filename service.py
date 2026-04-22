from db import resources, MENU

def has_resources(choice):
    ingredients = MENU[choice]["ingredients"]
    for ingredient, value in ingredients.items():
        if resources[ingredient] < value:
            print(f"Sorry, not enough {ingredient}.")
            return False
    return True