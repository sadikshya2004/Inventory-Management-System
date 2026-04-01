import datetime
def write(data):
    """ it writes the product list into sales.txt file
    each record is written in a new line and values are separted with comma.
    it handles exceptions that may occur during file operations."""
    try:
        with open("sales.txt", "w") as file:
            for i in data:
                file.write("{},{},{},{},{}\n".format(i[0], i[1], i[2], i[3], i[4]))
    except Exception as e:
        print("Error writing to file: {}".format(e))

def add_stock_invoice(data):
    """ it generates the invoice file for the added stock with
    vendor name and creates a timestamped filename
    and added the product with subtotal, VAT and grand total.
    it write the data to the file and handles exceptions."""
    try:
        current_time = datetime.datetime.now()
        timestamp = current_time.strftime("%Y_%m_%d_%H_%M_%S")
        vendor_name = input("Enter the vendor name: ")
        file_name = "add_stock_invoice_{}.txt".format(timestamp)

        with open(file_name, 'w') as file:
            file.write("Vendor Name:         {}\n".format(vendor_name))
            file.write("Date:                {}\n".format(current_time))
            file.write("=" * 80 + "\n")
            file.write("{:<20}{:<15}{:<10}{:<15}{:<15}\n".format("Shoe Type", "Brand", "Qty", "Price", "Total"))
            file.write("-" * 80 + "\n")

            subtotal = 0
            for each in data:
                shoe_type, brand, qty, price, total = each
                subtotal += total
                file.write("{:<20}{:<15}{:<10}{:<15}{:<15}\n".format(shoe_type, brand, qty, price, total))

            vat = subtotal * 0.13
            grand_total = subtotal + vat

            file.write("-" * 80 + "\n")
            file.write("{:<55}{:<15.2f}\n".format("Subtotal", subtotal))
            file.write("{:<55}{:<15.2f}\n".format("VAT (13%)", vat))
            file.write("{:<55}{:<15.2f}\n".format("Grand Total", grand_total))
            file.write("=" * 80 + "\n")

        print("Stock invoice saved as {}".format(file_name))
    except Exception as e:
        print("Error generating stock invoice: {}".format(e))

def sales_invoice(data, customer_name, discount):
    """it generates and save the sales invoice file with
    customwer name and timestamped filename.
    it appkies discount rules and VAT and saves the file.
    it writes the data to the file and handles exceptions.
    args:
        data: list of sold items
        customer_name: name of the customer
        discount: total discount applied
    """
    try:
        current_time = datetime.datetime.now()
        timestamp = current_time.strftime("%Y_%m_%d_%H_%M_%S")
        file_name = "sales_invoice_{}.txt".format(timestamp)

        with open(file_name, 'w') as file:
            file.write("Customer Name:       {}\n".format(customer_name))
            file.write("Date:                {}\n".format(current_time))
            file.write("=" * 80 + "\n")
            file.write("{:<20}{:<15}{:<10}{:<15}{:<15}\n".format("Shoe Type", "Brand", "Qty", "Price", "Total"))
            file.write("-" * 80 + "\n")

            subtotal = 0
            for each in data:
                shoe_type, brand, qty, price, total = each
                subtotal += total
                file.write("{:<20}{:<15}{:<10}{:<15}{:<15}\n".format(shoe_type, brand, qty, price, total))

            discount_amount = subtotal * discount
            vat = (subtotal - discount_amount) * 0.13
            grand_total = subtotal - discount_amount + vat

            file.write("-" * 80 + "\n")
            file.write("{:<55}{:<15.2f}\n".format("Subtotal", subtotal))
            file.write("{:<55}{:<15.2f}\n".format("Discount ({}%)".format(discount*100), discount_amount))
            file.write("{:<55}{:<15.2f}\n".format("VAT (13%)", vat))
            file.write("{:<55}{:<15.2f}\n".format("Grand Total", grand_total))
            file.write("=" * 80 + "\n")

        print("Sales invoice saved as {}".format(file_name))
    except Exception as e:
        print("Error generating sales invoice: {}".format(e))
