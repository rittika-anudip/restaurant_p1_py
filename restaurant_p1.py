
#menu
menu={
    "burger": 60,
    "coffee":70,
    "pizza":120,
    "tea":30,
    "salad":50,
    "soda":40,
}


total_bill=0
order_list=[]

print("----Welcome to our Restaurant-----\nPless check our menu......")

for item,price in menu.items():
    print(f"{item.title()}: {price}")


while(True):

   order=input("which items do you want?").lower()
  
   if order in menu:
    item_num=int(input( f"How many {order} do you want?"))


    total_bill+=menu[order]* item_num
    order_list.append(order)

    print(f"Added {order} to your list.")

   else:
    print(f"Sorry,We don't have {order}")

   more = input("would you want anything else(yes\\no)?:")

   if(more=="no"):
    break

   elif(more=="yes"):
    #print("what would you like to order ?:")
    # total_bill+=menu[order]
    # order_list.append(order)
    continue

print(order_list)
print(total_bill)
