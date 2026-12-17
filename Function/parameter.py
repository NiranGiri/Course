#def bus_ticket(start, end, distance):
#    print (f"From {start} to {end}, distance: {distance}")

#bus_ticket("Kathmandu", "Pokhara", 200)
#bus_ticket("Pokhara", "Kathmandu", 200)

def show_menu(menu):
    print("--- MENU ---")

    for item, price in menu.items():

        print(f"{item}: Rs. {price}")

tea_shop = {"tea": 20, "coffee": 50, }

momo_shop = {"veg momo": 120, "jhol momo": 150}

show_menu(tea_shop)
show_menu(momo_shop)