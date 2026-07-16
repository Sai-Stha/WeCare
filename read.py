def read_products():
    """
    Summary: Reads product data from a file and returns a list of product dictionaries

    Parameters: None

    Returns:
        list[dict]: A list containing dictionaries where each dictionary represents a product with following keys:
            'ID'(str): The ID of the product.
            'Name'(str): The name of the product.
            'Brand'(str): The brand of the product.
            'Quantity'(str): The availabe quantity of the product.
            'Selling Price'(str): The selling price of the product.
            'Country'(str): The name where product is made in.
    
    """
    # opening file in read mode
    file = open("products.txt", "r")
    lines = file.readlines()
    file.close()

    products = []
    # processing each line in the file
    for line in lines:
        parts = line.split(",")
        if len(parts) == 6:
            # creating a product dictionaires with formatted values
            product = {
                "ID": parts[0],
                "Name": parts[1],
                "Brand": parts[2],
                "Quantity": parts[3],
                "Selling Price": str(int(parts[4])*2),
                "Country": parts[5]
            }
            products.append(product)
    return products

def display_products(products):
    """
    Summary: Displays products in a formatted layout

    Parameters:
        'products' (list[dict]): List of product dictionaries to display

    Returns: None
    
    """
    # creating the header for invoice 
    print("\n\n    <================== WeCare Skin Products ==================>")
    print("\t\t\tNarayangarh,Chitwan")
    print("\t\t\tMob: 9744343795\n")

    # calculating the column width
    headers = ["ID","Name", "Brand", "Quantity", "Selling Price", "Country"]
    widths = [0, 0, 0, 0, 0, 0]
    
    # calculating the maximum width for each column
    for i in range(len(headers)):
        widths[i] = len(headers[i])
    
    for p in products:
        for i in range(len(headers)):
            value = p[headers[i]]
            if len(value) > widths[i]:
                widths[i] = len(value)

    # printing the headers
    for i in range(len(headers)):
        print(headers[i] + " " * (widths[i] - len(headers[i]) + 2), end="")
    print()
    
    # printing the separator lines
    for w in widths:
        print("-" * (w + 2), end="")
    print()
    
    # printing the product rows
    for product in products:
        for i in range(len(headers)):
            val = product[headers[i]]
            print(val + " " * (widths[i] - len(val) + 2), end="")
        print()
    
    print("\n\t\t<=== Premium skincare product in the Town ===>\n\n")