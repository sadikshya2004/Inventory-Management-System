from read import read_sales_data
from operation import add_stock, purchase, sell_item
from write import write 

def main():
    """Main function to run the SpeedzWear Wholesale System.
    it displays a options of the choices for the user and reads
    sales.txt file to get the data .
    And it calls the functions according the user choice .
    Allow user to displayitems. add new product and the choices that are given in the code.
    it makes sure to handle the invalid input by the used of try and except blocks.
    """
    while True: 
        try:
            print("\n..... Welcome to SpeedzWear Wholesale System .....")
            print("1. Display Items")
            print("2. Add New Product")
            print("3. Add Stock of Item")
            print("4. Sell Item")
            print("5. Exit")
            choice = int(input("Enter a choice of number between 1 to 5: "))
            data = read_sales_data("sales.txt")
            if choice == 1:
                for item in data:
                    print(item)
            elif choice == 2:
                purchase(data)
            elif choice == 3:
                add_stock(data)
            elif choice == 4: 
                sell_item(data)
            elif choice == 5:
                print("Thank you for visiting SpeedzWear System!")
                break
            else:
                print("Please enter a valid choice from 1 to 5.")
        except ValueError:        #Exception handling for invalid input
            print("Invalid input! Please enter a number.")
        except Exception as e:
            print("An unexpected error occurred: {}".format(e))
""" this is the main funnction to run the program"""
if __name__ == "__main__":
    main()
