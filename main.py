import read
import operation
import write

products = read.read_products()

# Main menu loop
while True:

    # Options for user to perform the functions
    print("\nOptions:")
    print("1. Make a purchase")
    print("2. Restock products")
    print("3. Exit")
    choice = input("Enter your choice: ")
    if choice == '1':
        operation.handle_purchase(products)
    elif choice == '2':
        operation.handle_restock(products)
    elif choice == '3':
        write.save_products(products)
        print("Thanks for visiting our shop!! Take Care!")
        break
    else:
        print("Invalid choice. Please try again.")