from datetime import datetime
import write
from read import display_products

def handle_purchase(products):
    """
    Summary: Handles the product purchase work flow and includes stock updates

    Parameters:
        'products'(list[dict]): List of product dictionaries to modify

    Returns: None

    """
    display_products(products)
    transaction_items = []
    customer_name = input("Enter customer name: ")
    trans_time = datetime.now()
    transaction_date = str(trans_time).split('.')[0]
    clean_timestamp = transaction_date.replace('-','').replace(':','').replace(' ' ,'')
    
    while True:
        product_id = input("Enter product ID (or 'done' for billing): ")
        if product_id.lower() == 'done':
            break

        product = None
        for p in products:
            if p["ID"] == product_id:
                product = p
                break

        if not product:
            print("Product not found.")
            continue

        try:
            current_stock = int(product["Quantity"])
        except:
            current_stock = 0
        quantity_paid = input("Enter quantity to buy (" + str(current_stock) + " items left): ")

        try:
            quantity_paid = int(quantity_paid)
            if quantity_paid <= 0:
                print("Quantity must be positive.")
                continue
        except:
            print("Invalid quantity.")
            continue

        free_quantity = quantity_paid // 3
        total_needed = quantity_paid + free_quantity

        if total_needed > current_stock:
            print("Cannot make purchase as the quantity exceeds stock. Stock quantity:" + str(current_stock) + "\t Processed quantity: " + str(total_needed))
            continue

        product["Quantity"] = str(current_stock - total_needed)
        selling_price = int(product["Selling Price"])
        total_price = quantity_paid * selling_price
        transaction_items.append({
            "product": product,
            "quantity_paid": quantity_paid,
            "free_quantity": free_quantity,
            "total_price": total_price
        })
        print("Product added to transaction.")
    
    if not transaction_items:
        print("No products in transaction.")
        return
    
    total_amount = 0
    for item in transaction_items:
        total_amount += item["total_price"]

    invoice_name = write.write_purchase_invoice(customer_name, transaction_date, transaction_items, total_amount, clean_timestamp)
    
    print("\nInvoice Details:\n")
    print("    <================== WeCare Skin Products ==================>")
    print("\t\t\tNarayangarh,Chitwan")
    print("\t\t\tMob: 9744343795")
    print("Customer Name: ",customer_name)
    headers = ["Product", "Brand", "Sold", "Free", "Price"]
    widths = [0, 0, 0, 0, 0]

    for i in range(len(headers)):
        widths[i] = len(headers[i])
    
    for item in transaction_items:
        p = item["product"]
        vals = [
            p["Name"],
            p["Brand"],
            str(item["quantity_paid"]),
            str(item["free_quantity"]),
            str(item["total_price"])
        ]

        for i in range(5):
            if len(vals[i]) > widths[i]:
                widths[i] = len(vals[i])
    
    for i in range(5):
        print(headers[i] + " " * (widths[i] - len(headers[i]) + 2), end="")
    print()
    
    for w in widths:
        print("-" * (w + 2), end="")
    print()
    
    for item in transaction_items:
        p = item["product"]
        parts = [
            p["Name"],
            p["Brand"],
            str(item["quantity_paid"]),
            str(item["free_quantity"]),
            str(item["total_price"])
        ]

        for i in range(5):
            print(parts[i] + " " * (widths[i] - len(parts[i]) + 2), end="")
        print()
    
    print("\nTotal Amount:", total_amount)
    write.save_products(products)
    print("\n\t<=== Thanks for purchasing! Do visit us again. ===>\n\n")
    print("Invoice generated:", invoice_name)

    print("\n\nUpdated Product List:\n\n")
    display_products(products)

def handle_restock(products):
    """
    Summary: Handles product restocking work flow and includes price updates
    Parameters: 
        'products'(list[dict]): List of product dictionaries to modify
    Returns: None
    """
    display_products(products)
    vendor_name = input("Enter the vendor name: ")
    restock_items = []
    trans_time = datetime.now()
    transaction_date = str(trans_time).split('.')[0]
    clean_timestamp = transaction_date.replace('-','').replace(':','').replace(' ','')

    while True:
        product_id = input("\nEnter product ID to restock (or 'done' for billing): ")
        if product_id.lower() == 'done':
            break

        product = None
        for p in products:
            if p["ID"] == product_id:
                product = p
                break

        if not product:
            print("Product not found.")
            continue

        try:
            current_stock = int(product["Quantity"])
        except:
            current_stock = 0

        add_quantity = input("Enter quantity to add to current stock (" + str(current_stock) + " available): ")
        try:
            add_quantity = int(add_quantity)
            if add_quantity < 0:
                print("Quantity cannot be negative.")
                continue
        except:
            print("Invalid quantity.")
            continue

        new_total = current_stock + add_quantity
        product["Quantity"] = str(new_total)

        change_price = input("Change cost price? (y/n) ").lower()
        cost_price = int(product["Selling Price"]) // 2  # Original cost price

        if change_price == 'y':
            new_cost = input("Enter new cost price: ")
            try:
                new_cost = int(new_cost)
                if new_cost < 0:
                    print("Cost price cannot be negative. Keeping previous price.")
                else:
                    product["Selling Price"] = str(new_cost * 2)
                    cost_price = new_cost  # Update to new cost price
            except:
                print("Invalid cost price. Keeping previous price.")

        restock_items.append({
            "product": product,
            "add_quantity": add_quantity,
            "cost_price": cost_price
        })
        print("\nProduct " + product['ID'] + " restocked successfully. New quantity: " + str(new_total) + "\n")

    if not restock_items:
        print("No products restocked.")
        return

    # Calculate totals
    total_cost = 0
    vat = 0
    total_with_vat = 0
    for item in restock_items:
        total_cost += item['add_quantity'] * item['cost_price']
    vat = total_cost * 0.13
    total_with_vat = total_cost + vat

    # Generate invoice
    invoice_name = write.write_restock_invoice(transaction_date, restock_items, total_cost, vat, total_with_vat, clean_timestamp)

    # Display invoice
    print("\nRestock Invoice Details:\n")
    print("\t<========== " + vendor_name + " ==========>\n")
    headers = ["Item ID", "Name", "Brand", "Qty Added", "Unit Cost", "Total"]
    widths = [0,0,0,0,0,0]

    for i in range(len(headers)):
        widths[i] = len(headers[i])

    # Determine column widths
    for item in restock_items:
        p = item["product"]
        values = [
            p["ID"],
            p["Name"],
            p["Brand"],
            str(item["add_quantity"]),
            str(item["cost_price"]),
            str(item["add_quantity"] * item["cost_price"])
        ]

        for i in range(len(values)):
            if len(values[i]) > widths[i]:
                widths[i] = len(values[i])

    # Print headers
    for i in range(len(headers)):
        print(headers[i] + " " * (widths[i] - len(headers[i]) + 2), end="")
    print()

    # Print separator
    for w in widths:
        print("-" * (w + 2), end="")
    print()

    # Print items
    for item in restock_items:
        p = item["product"]
        parts = [
            p["ID"],
            p["Name"],
            p["Brand"],
            str(item["add_quantity"]),
            str(item["cost_price"]),
            str(item["add_quantity"] * item["cost_price"])
        ]

        for i in range(len(parts)):
            print(parts[i] + " " * (widths[i] - len(parts[i]) + 2), end="")
        print()

    # Print totals
    print("\nTotal Cost: " + str(round(total_cost, 2)))
    print("VAT (13%): " + str(round(vat, 2)))
    print("Total with VAT: " + str(round(total_with_vat, 2)))
    print("\nInvoice generated: " + invoice_name)

    write.save_products(products)
    print("\n\nUpdated Product List:\n\n")
    display_products(products)