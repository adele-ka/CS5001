'''
CS5001
Homework 1 - Drink Order
Spring 2026
21 Jan 26
Adele Ka
'''
#Constants
small = 3.50
medium = 4.50
large = 5.50
espresso = 0.75
alt_milk = 0.60
flavour = 0.50
discount = 0.85
discount_15 = 0.15


def main():
    print ("Welcome to The Byte-Sized Cafe Tip Calculator!")

    #Input drink size <- one time loop
    drink_size = input("What size drink? (small/medium/large): ").lower()
    if drink_size == "small":
        size = small
            
    elif drink_size == "medium":
        size = medium
        
    elif drink_size == "large":
        size = large
        
    else:
        print ("\nOnly input 'small', 'medium' or 'large'\n")
        drink_size = input("What size drink? (small/medium/large): ").lower()
        if drink_size == "small":
            size = small
            
        elif drink_size == "medium":
            size = medium
        
        elif drink_size == "large":
            size = large

    #Input total espresso shots <- one time loop, if wrong input again, will fail after input completion
    try:
        espresso_input = int(input("How many extra espresso shots?: "))
        if espresso_input >=0:
            pass
    except ValueError:
        print ("\nWhole numbers only")
        espresso_input = int(input("How many extra espresso shots?: "))
    

    #Input alternative milk <- one time loop, if wrong input again, will fail after input completion
    has_altmilk = input("Alternative milk? (yes/no): ").lower()
    if has_altmilk == "yes" or has_altmilk == "no":
        pass
    else:
        print ("\nMust be yes or no\n")
        has_altmilk = input("Alternative milk? (yes/no): ").lower()

    #Input total flavour shots <- one time loop, if wrong input again, will fail after input completion
    try:
        total_flavour = int(input("How many flavour syrup pumps?: "))
        if total_flavour >=0:
            pass
    except ValueError:
        print ("\nWhole numbers only\n")
        total_flavour = int(input("How many flavour syrup pumps?: "))
            

    #Input student ID <- one time loop, if wrong input again, will fail after input completion
    has_id = input("Do you have a student ID? (yes/no): ").lower()
    if has_id == "yes" or has_id == "no":
        pass
    else:
        print ("\nMust be yes or no\n")
        has_id = input("Do you have a student ID? (yes/no): ").lower()


    #Define cost calculations
    espresso_cost = espresso_input * espresso
    milk_cost = alt_milk if (has_altmilk == "yes") else 0
    flavour_cost = total_flavour * flavour
    
     
    #Print Order Summary
    print("--- Order Summary ---")
    print(f"Base drink ({drink_size}):{' ':<15}${size:>.2f}")
    print(f"Extra shots ({espresso_input}):{' ':<18}${espresso_cost:>.2f}")
    print(f"Alternative milk:{' ':<17}${milk_cost:>.2f}")
    print(f"Flavour Syrup ({total_flavour}):{' ':<16}${flavour_cost:>.2f}")


    # Define Subtotal
    subtotal = size + espresso_cost + milk_cost + flavour_cost
    print("--------------------------------")
    print(f"Subtotal:{' ':<25}${subtotal:>.2f}")
    
    student_price = 0.00
    large_discount = 0.00
    total = subtotal

    # Define discounts
    if has_id == "no" and (subtotal > 7 and (size == large)):
        large_discount = (subtotal - 1)
        total = large_discount
        print(f"Large discount:{' ':>18}-${1.00:>.2f}")

    elif has_id == "yes":
        student_price = subtotal * discount
        student_discount = round((subtotal * discount_15), 2)
        total = student_price
        print(f"Student Discounts (15%):{' ':>10}-${student_discount:>.2f}")

    print ("--------------------------------")
    print(f"Total:{' ':<28}${total:>.2f}")
    
    
if __name__ == "__main__":
    main()



'''
Test case #1:
Input: Small, 0 shots, no alt milk, 0 syrups, no student ID
Expected Output: Subtotal $3.50, No discount, Total $3.50

Test case #2:
Input: Large, 2 shot, no alt milk,  syrups, student ID
Expected Output: Subtotal $7.00, Student Discount, total 5.95

Test case #3: 
Input: Medium, 2 shots, 1 alt milk, 2 syrup, student ID
Expected Output: sub total 7.60, student discount, total 6.46

Test case #4:
Input: Large, 5 shot, no alt milk, 2 syrup, no student ID
Expected Output: subt total 10.85, large discount, total 9.85
'''
