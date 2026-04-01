def read_sales_data(file_path): 
    """Reads sales data from a file and returns it as a list of lists.
    it read the data from line by line ans split by comma and
    convert the values to appropriate data types.and returns data as list
    of lists. and handles file not found and other exceptions.
"""
    list_new = []
    try:
        with open(file_path, "r") as file:
            data = file.readlines()
            for i in data:
                new = i.strip()
                if new:
                    record = new.split(",")
                    list_new.append([record[0], record[1], int(record[2]), float(record[3]), record[4]]) 
    except FileNotFoundError:
        print("Error: File '{}' not found.".format(file_path))
    except Exception as e:
        print("Error reading file: {}".format(e))
    return list_new
