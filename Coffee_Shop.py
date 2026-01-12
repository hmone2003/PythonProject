#Coffee shop (mini project)

def show_welcome_msg():
    print("\n")
    print("Welcome to the Pollen Coffee shop")
    print("*" * 30)
    print("\tHello Customer!")
    print("*" * 30)
    print("""
    Available Menu
        
    1.Coffee
    2.Tea
    3.Smothie
        
    """)

def main():
    base_price = 3.0
    cup_price = 1.0
    total_price = 0

    drink_type = input("Please select a drink type(1,2 or 3) : ").strip()#remove space
    drink_type = int(drink_type) # change to integer

    if drink_type == 1:
        print("""
            Available Coffee type!
            Hot
            Iced
    """)
        coffee_type = input("Please select a coffee type(Hot or Iced ) :").strip()
        if coffee_type == "Hot":
            base_price += 0.5
        elif coffee_type =="Iced":
            base_price = base_price
        else:
            print("We just selected hot coffee for you!")
        selected = "Coffee"
        c_type=coffee_type#for total ouput
    elif drink_type == 2:
        print("""
            Available Tea Type!
            Green Tea
            Myanmar Tea
            """)
        tea_type = input("Please select a tea type(Green or Myanmar) :").strip()
        if tea_type =="Green":
            base_price += 0.5
        elif tea_type == "Myanmar":
            base_price +=0.2
        else:
            print("We just selected Myanmar tea for you!")
        selected = "Tea"
        t_type = tea_type
    elif drink_type == 3:
        print("""
            Available Smothie flavour!
            Stawberry
            Kiwi
            """)
        smothie_type = input("Please select a smothie flavour (Stawberry or Kiwi) :").strip()
        if smothie_type == "Stawberry":
            base_price += 0.5
        elif smothie_type == "Kiwi":
            base_price += 0.3
        else:
            print("We just selected Stawberry smothie for you!")
        selected = "Smothie"
        s_type = smothie_type
    else:
        print("Do not have any other option\nPlease restart the program!")

    cup_size = input("Please select cup size (Small,Medium,large): ").strip()

    if cup_size == "Small":
        cup_price = cup_price
    elif cup_size == "Medium":
        cup_price += 0.5
    elif cup_size == "Large":
        cup_price += 1.0
    else:
        print("We can't have any other cup size.\nWe just selected small size for you!")
        cup_price = cup_price
        cup_size = "Small"

    total_price = base_price + cup_price

    print("\n")
    print("*" *30)
    print("\tYour order summary")
    print("*" * 30)
    print(f"Drink type: {selected}")
    if selected == "Coffee":
        print(f"Type: {c_type}")
    elif selected == "Tea":
        print(f"Type: {t_type}")
    elif selected == "Smothie":
        print(f"Flavor : {s_type}")
    print(f"Size : {cup_size}")
    print("*" * 30)
    print(f"Total price : {total_price}$")
    print("*" * 30)

try:
    show_welcome_msg()
    main()
except Exception:
    print("We don't have any other option")
    print("Please restart the program")
    exit(1) # process stop with error