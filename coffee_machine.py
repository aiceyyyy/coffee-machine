MENU = {
    "espresso": {
    "ingredients": {
        "water": 50,
        "milk": 0,
        "coffee": 18,
    },
    "cost": 1.50,
},
    "latte": {
    "ingredients": {
        "water": 50,
        "milk": 150,
        "coffee": 24,
    },
    "cost": 2.50,
},
    "cappuccino": {
    "ingredients": {
        "water": 250,
        "milk": 100,
        "coffee": 18,
    },
    "cost": 3.00,
},
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
    "money": 0,
}

def checkMachineResources(data):
    if data["ingredients"]["water"] <= resources["water"] and data["ingredients"]["milk"] <= resources["milk"] and data["ingredients"]["coffee"] <= resources["coffee"]:
        return True # enough
    else: return False # not enough

terminated = False

print("Welcome to the Coffee Machine")

while not terminated:
    user_order = input(f"Please place your order.\n"
                       f"1. Espresso - ${MENU["espresso"]["cost"]}\n"
                       f"2. Latte - ${MENU["latte"]["cost"]}\n"
                       f"3. Cappuccino - ${MENU["cappuccino"]["cost"]}\nType 'Espresso', 'Latte' or 'Cappuccino': ").lower()

    order_data = MENU[user_order]
    if not checkMachineResources(order_data):
        terminated = True
        print("Machine has ran out of resources, please try again later")
        continue

    print(f"Your order is ${order_data["cost"]}. Please select amount of coins put: ")

    confirmed_payment = True
    while confirmed_payment:
        penny_amount = int(input("Penny amount: "))
        nickel_amount = int(input("Nickel amount: "))
        dime_amount = int(input("Dime: "))
        quarter_amount = int(input("Quarter amount: "))
        half_dollar_amount = int(input("Half dollar coins amount: "))
        dollar_amount = int(input("Dollar coins amount: "))

        confirm = input("Has money been inserted correctly? Type 'yes' or 'no': ").lower()
        if confirm == "yes":
            confirmed_payment = False
        else:
            print("---")

        money_inserted = penny_amount * 0.01 + nickel_amount * 0.05 + dime_amount * 0.1 + quarter_amount * 0.25 + half_dollar_amount * 0.5 + dollar_amount

        cost = order_data["cost"]
        change = 0
        if confirm == "no":
            continue
        if cost > money_inserted:
            print("Insufficient funds inserted. Money returned, please insert coins again.")
            print("---")
            confirmed_payment = True
            continue
        else:
            print("---")
            change = money_inserted - cost
            print(f"Change: ${change}")
            print(f"Transaction successful.")
            print("---")
            end = input("Type 'yes' if you wish to buy something again, type 'no' if otherwise: ").lower()
            if end == "no":
                terminated = True

            resources["money"] += cost
            resources["milk"] -= order_data["ingredients"]["milk"]
            resources["water"] -= order_data["ingredients"]["water"]
            resources["coffee"] -= order_data["ingredients"]["coffee"]