# Assessment 2
import time
print ("\n\tPlease wait, Starting up the Vending Machine...")
time.sleep(2.2) #give the print a loading time 
items = {"A1": {"ItemName": 'Water', "price": .90},
        "A2": {"ItemName": 'Mountain Dew', "price": 2.40},
        "B1": {"ItemName": 'Snickers',"price": 1.95},
        "B2": {"ItemName": 'Popcorn', "price": 8.00}, 
        "C1": {"ItemName": 'Rani',"price": 2.00},
        "C2": {"ItemName": 'Oman chips', "price": 1.90},
        }

print ('     ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
print ("     ||Welcome to my Vending Machine||")
print ('     ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')

def menu_display(): #displays the menu.

    print("\n\t\t\t       menu")
    print('\n~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
    
    for code, details in items.items():
        
        item_name = details["ItemName"]
        
        item_price = details.get("price") or details.get("price") 
        
        print(f"Number: {code} | Item: {item_name:12} | Price: ${item_price:.2f}") 

    print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
balance = 0

def withdrawal(): #this inserts cash into ur balance
    global balance #global statements are usually used to operate outside the function
    while True:
        try:
            input_money = float(input("\nInsert cash (1-100 coins or cash only): "))
        
            if 1 <= input_money <= 100: 
                balance += input_money
                print(f"\nYour balance is {balance} aed")
                break
            else:
                print("\nInvalid amount! Please enter cash between 1 and 100.")
        except ValueError:
            print("\nInvalid input. Please enter a number.")

def item_choice(): #this functions' main purpose is for the order taking
    global balance 
    global price
    global item_name
    print ("\n\t\t\t    Please wait...")
    time.sleep(1)
    print ('\n\t   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
    print ('\n\t   -|| Order Process Started ||-')
    print ('\n\t   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~')
    user = input("\nPlease select your item code (Example: A1): ").strip().capitalize() 
    if user not in items:
        print ("\nInvalid Item code. Please try again!")
    item_details = items[user]
    item_name = item_details.get("ItemName")
    
    price = item_details.get("price") or item_details.get("price")
    
    while True:
        try:
            input_balance = input(f"\nYour current balance is {balance}\n\nWould you like to add money?(Y/N): ").strip().capitalize()
            if input_balance == 'Y':
                withdrawal() 
                print ("\nProceeding towards payment..")
                time.sleep(2)
                purchase() 
                break
                
            elif input_balance == 'N':
                print (f"\nYour current balance is {balance}aed.")
                print ("\nProceeding towards payment..")
                time.sleep(2)
                purchase() 
                break
            
            else:
                print ("\nThat's not a proper input. \n\nPlease try again")
        except ValueError:
            print ("\nThat's not a proper input. \n\nPlease try again")
            
def purchase(): #Function for paying 
    global balance
    global price
    global item_name
    
    if balance < price: #calls the function again when user balance is insufficient
        print ("\nYou don't have enough in your balance please insert cash")
        withdrawal()
        
    pay = input("\nPlease confirm your purchase (Y/N): ").strip().capitalize()
        
    if pay == "Y":
        balance = balance - price
        print (f"\nHere's your {item_name}! \nYour current balance is {balance} aed")
        Continue_function()
        
    elif pay == 'N':
        print ("\n\tPayment cancelled.")
        Continue_function()

def Continue_function(): #for continuin got shop
    global balance
    Continue = input("\nWould you like to continue shopping?(Y/N): ").strip().capitalize()
    time.sleep(2)
    
    if Continue == 'Y':
        print ("\n\tProceeding back to menu..")
        time.sleep(2)
        menu_display()
        item_choice()
        
    elif Continue == 'N': 
        print (f"\nThank you for your purchase! \n\nHere's your {balance} aed!")
        time.sleep(2)
    
    else:
        print ("\nThat's not a proper input. \n\nPlease try again")
        Continue_function() #Recalls the function.

menu_display()
item_choice() 