'''
CS5001
Homework 1 - Menu Helper
Spring 2026
21 Jan 26
Adele Ka
'''

def main():
    print ("Welcome to The Byte-sized Café Menu Helper!\n")

    #Input selection
    input_drink = input("Enter a drink (number, abbreviation, or name):").lower()
    
    if (input_drink == "1") or (input_drink == "esp") or (input_drink == "espresso"):
        name = "Espresso"
        base = 3.00
        caffeine = "High"
        
    elif (input_drink == "2") or (input_drink == "amr") or (input_drink == "americano"):
        name = "Americano"
        base = 3.50
        caffeine = "High"

    elif (input_drink == "3") or (input_drink == "lat") or (input_drink == "latte"):
        name = "Latte"
        base = 4.50
        caffeine = "Medium"

    elif (input_drink == "4") or (input_drink == "cap") or (input_drink == "cappucino"):
        name = "Cappucino"
        base = 4.50
        caffeine = "Medium"

    elif (input_drink == "5") or (input_drink == "moc") or (input_drink == "mocha"):
        name = "Mocha"
        base = 5.00
        caffeine = "Medium"
                                    
    elif (input_drink == "6") or (input_drink == "chi") or (input_drink == "chai latte"):
        name = "Chai Latte"
        base = 4.75
        caffeine = "Low"

    elif (input_drink == "7") or (input_drink == "hch") or (input_drink == "hot chocolate"):
        name = "Hot Chocolate"
        base = 4.00
        caffeine = "None"

    else: #Return to main - recursion
        print("\nWrong input, try again\n")
        main()
        return

    print("\n--- Drink Information ---")
    print(f"Name:          {' ':<2}{name}")
    print(f"Base Price:    {' ':<2}${base:>.2f}")                                    
    print(f"Caffeine Level:{' ':<2}{caffeine:}")
    print(f"\nEnjoy your drink!")
    
if __name__ == "__main__":
    main()
