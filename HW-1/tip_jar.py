'''
CS5001
Homework 1 - Tip Jar
Spring 2026
21 Jan 26
Adele Ka
'''
# Constant Denominations
ten_bill = 10
five_bill = 5
toonie = 2
loonie = 1
quarter_coin = 25
    
def main():
    print ("Welcome to The Byte-Sized Cafe Tip Calculator!")
    total_tip = float(input("Enter the total amount in the tip jar: $"))
    baristas = int(input("Enter the number of baristas on shift: "))
    if total_tip == 0 and baristas == 0:
        print("Why are you trying to use this tip calculator?")
    elif total_tip == 0 and baristas > 0:
        print("So sad, your service is bad!")

    # Calculate shared tips floored
    share_in_cents = int((total_tip/baristas) * 100)
    share_floored = ((share_in_cents // 25) * 25)/100

    # Calculate int dollars and int cents
    total_dollars = share_in_cents//100
    total_cents = share_in_cents%100


    # Define breakdown utilizing highest denominations first
    tens = int(total_dollars//10)
    fives = int((total_dollars%ten_bill)//five_bill)
    toonies = int((total_dollars%five_bill)//toonie)
    loonies = int((total_dollars%toonie)//loonie)
    quarters = int((total_cents//quarter_coin))

    print (f"Each barista receives: ${share_floored}")
    print ("\nBreakdown:")
    print (f"  {tens} ten-dollar bill(s)")
    print (f"  {fives} five-dollar bill(s)")
    print (f"  {toonies} toonie(s)")
    print (f"  {loonies} loonie(s)")
    print (f"  {quarters} quarter(s)")
    print ("\nThanks for using the tip calculator!")
    
if __name__ == "__main__":
    main()
    
'''
Test Case #1:
Input:
Total tips = $23.00
Number of baristas = 2
Expected Output:
Each barista receives: $11.50
1 ten, 0 fives, 0 toonies, 1 loonie, 2 quarters

Test Case #2:
Input:
Total tips = $7.67
Number of baristas = 2
Expected Output:
Each barista receives: $3.75
0 ten, 0 fives, 1 toonies, 1 loonie, 3 quarters

Test Case #3:
Input:
Total tips = $66666.66
Number of baristas = 5
Expected Output:
Each barista receives: $13333.25
1333 ten, 0 fives, 1 toonies, 1 loonie, 1 quarters

Test Case #4:
Input:
Total tips = $250
Number of baristas = 5
Expected Output:
Each barista receives: $50
5 ten, 0 fives, 0 toonies, 0 loonie, 0 quarters

'''
