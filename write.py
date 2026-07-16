def save_products(products):
    """
    Summary: Save product data which is changed back to the products.txt file

    Parameters:
        'products' (list[dict]): List of product dictionaires to save which are changed

    Returns: None
    
    """
    file = open("products.txt", "w")
    for product in products:
        cost_price = str(int(product["Selling Price"]) // 2)
        line = ",".join([
            product["ID"],
            product["Name"],
            product["Brand"],
            product["Quantity"],
            cost_price,
            product["Country"]
        ]) + "\n"
        file.write(line)
    file.close()

def write_purchase_invoice(customer_name, transaction_date, transaction_items, total_amount, clean_timestamp):
    """
    Summary: Generates a purchase invoice text file

    Parameters:
        'customer_name' (str): Name of the customer
        'transaction_date' (str): Date string of the transaction
        'transaction_items' (list[dict]): List of transaction items where each item contains the following:
            - 'product'(dict)
            - 'quantity_paid'(int)
            - 'free_quantity'(int)
            - 'total_price'(int)
        'total_amount'(int): Total purchase amount
        'clean_timestamp'(str): Timestamp for filename

        Returns:
            'invoice_name'(str): Name of the generated invoice file
    
    """
    invoice_name = "invoice_" + customer_name + "_" + clean_timestamp + ".txt"
    display_time = transaction_date 

    f = open(invoice_name, "w") 
    try:
        f.write("Customer: " + customer_name + "\n")
        f.write("Date: " + display_time + "\n")
        f.write("Products:\n")
        for item in transaction_items:
            p = item["product"]
            line = p["Name"] + " | " + p["Brand"] + " | Sold: " + str(item["quantity_paid"]) + " | Free: " + str(item["free_quantity"]) + " | Price: " + str(item["total_price"]) + "\n"
            f.write(line)
        f.write("Total Amount: " + str(total_amount) + "\n")
    except:
        print("Error occurred during invoice creation!")
    f.close()
    return invoice_name

def write_restock_invoice(transaction_date, restock_items, total_cost, vat, total_with_vat, clean_timestamp):
    """
    Summary: Generates a restock invoice text file for multiple items

    Parameters:
        'transaction_date'(str): Date string of transaction
        'restock_items'(list[dict]): List of restock items
        'total_cost'(float): Total cost before VAT
        'vat'(float): VAT amount
        'total_with_vat'(float): Total cost with VAT
        'clean_timestamp'(str): Timestamp for filename
        
    Returns:
        'invoice_name'(str): Name of generated invoice file
    """
    invoice_name = "restock_" + clean_timestamp + ".txt"
    f = open(invoice_name, "w")
    try:
        f.write("Restock Invoice\n")
        f.write("Date: " + transaction_date + "\n")
        f.write("Items:\n")
        for item in restock_items:
            p = item["product"]
            line = (p["ID"] + " | " + p["Name"] + " | " + p["Brand"] + " | Qty: " + str(item["add_quantity"]) + " | Unit Cost: " + str(item["cost_price"]) + " | Total: " + str(item["add_quantity"] * item["cost_price"]) + "\n")
            f.write(line)
        f.write("Total Cost: " + str(round(total_cost, 2)) + "\n")
        f.write("VAT (13%): " + str(round(vat, 2)) + "\n")
        f.write("Total with VAT: " + str(round(total_with_vat, 2)) + "\n")
    except:
        print("Error creating restock invoice!")
    f.close()
    return invoice_name