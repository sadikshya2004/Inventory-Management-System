from write import write, add_stock_invoice, sales_invoice
def purchase(data):
    """ This is the function to add the new product to the sales.txt file.
    it take the data and append the new product to the list.
    it save the updated data to sales.txt file
    it also allow user to add more than one product at a time"""
    while True:
        try:
            shoe_type = input("Enter shoe type: ").strip()
            brand = input("Enter brand of the shoe: ").strip()
            qty = int(input("Enter quantity of the product: "))
            price = float(input("Enter price of the product: "))
            origin = input("Enter origin of the product (domestic/international): ").strip().lower()
            list_item = [shoe_type, brand, qty, price, origin]
            data.append(list_item)
            print("\nNew Product added successfully!")
            print("Shoe Type : {}".format(shoe_type))
            print("Brand     : {}".format(brand))
            print("Quantity  : {}".format(qty))
            print("Price     : ${}".format(price))
            print("Origin    : {}\n".format(origin))
        except ValueError:
            print("Invalid input! Quantity must be an integer and price must be a number.")
            continue
        question = input("Do you want to add more product? (yes/no): ")
        if question.lower() != "yes":
            break
    write(data)

def add_stock(data):
    """this function updates the quantity or stock of an prodcut that exist in the list.
    it takes the input from the user for shoe type and quantity to be added.
    it updates the quantiy of product and save it and also generates the invoice file for the added stock with 
    vendor name and timestamp."""
    data_for_invoice = []
    while True:
        try:
            product_name = input("Enter a shoe type: ").strip()
            qty = int(input("Enter quantity to add: "))
            found = False
            for i in range(len(data)):
                if data[i][0].lower() == product_name.lower():   # case-insensitive compare
                    data[i][2] += qty
                    print("The updated stock of {} is {}".format(data[i][0], data[i][2]))
                    data_for_invoice.append([data[i][0], data[i][1], qty, data[i][3], qty * data[i][3]])
                    found = True
                    write(data)
                    break
            if not found:
                print("Product not found!")
        except ValueError:
            print("Invalid input! Quantity must be an integer.")
            continue
        question = input("Do you want to add more stock? (yes/no): ")
        if question.lower() != "yes":
            break
    if data_for_invoice:
        add_stock_invoice(data_for_invoice)

def sell_item(data):
    """it handles the selling of the items from the stock.
    it prompts for the shoe type and quantity to be sold and checks the enough 
    quantity is available or not and updates the stock after selling.
    calculates total by appyling discount rules like 5% discount for more than 10 items and extra 7% for domestic products.
    it saves the update and genrates the sales invoice txt file with discount and VAT"""
    data_for_invoice = []
    customer_name = input("Enter customer name: ")
    total_discount = 0
    while True:
        try:
            product_name = input("Enter a shoe type to sell: ").strip()
            qty = int(input("Enter quantity: "))
            found = False
            for i in range(len(data)):
                if data[i][0].lower() == product_name.lower():
                    if data[i][2] >= qty:
                        data[i][2] -= qty
                        total = qty * data[i][3]
                        discount = 0
                        if qty > 10:
                            discount += 0.05
                            if data[i][4].lower() == "domestic":
                                discount += 0.07
                        total_discount = max(total_discount, discount)
                        data_for_invoice.append([data[i][0], data[i][1], qty, data[i][3], total])
                        print("\n Sale Successful!")
                        print("Shoe Type     : {}".format(data[i][0]))
                        print("Brand         : {}".format(data[i][1]))
                        print("Quantity Sold : {}".format(qty))
                        print("Remaining Stock: {}\n".format(data[i][2]))
                         # Show updated product row only
                        print("Updated Product Details: ")
                        print(data[i])
                        print("Sold {} of {}".format(qty, data[i][0]))
                        found = True
                        write(data)
                    else:
                        print("Not enough stock available.")
                    break
            if not found:
                print("Product not found!")
        except ValueError:
            print("Invalid input! Quantity must be an integer.")
            continue
        question = input("Do you want to sell more items? (yes/no): ")
        if question.lower() != "yes":
            break
    if data_for_invoice:
        sales_invoice(data_for_invoice, customer_name, total_discount)
