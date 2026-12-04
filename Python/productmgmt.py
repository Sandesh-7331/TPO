menu = {
    1: ["Vada Pav", 20],
    2: ["Samosa", 20],
    3: ["Bhel", 35],
    4: ["Cold coco", 30]
}

print("Menu:", menu)
bill = 0

while True:
    menu_id = int(input("\nEnter Menu ID to buy: "))
    
    if menu_id == 0:
        break
        
    qty = int(input("Enter quantity: "))
    bill = bill + (menu[menu_id][1] * qty)
    print("Added:", menu[menu_id][0])

print("\nTotal Bill:", bill)