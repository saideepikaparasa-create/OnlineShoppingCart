products = {
    1: {"name": "Laptop", "price": 50000},
    2: {"name": "Mobile", "price": 20000},
    3: {"name": "Headphones", "price": 2000},
    4: {"name": "Keyboard", "price": 1000}
}

cart = []

while True:

    print("\n===== Online Shopping Cart =====")
    print("1. View Products")
    print("2. Add Product")
    print("3. View Cart")
    print("4. Remove Product")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\n===== Products =====")

        for product_id, product in products.items():
            print(product_id, "-", product["name"], "- ₹", product["price"])

    elif choice == "2":
        print("\n===== Products =====")

        for product_id, product in products.items():
            print(product_id, "-", product["name"], "- ₹", product["price"])

        product_id = int(input("Enter product ID: "))

        if product_id in products:
            cart.append(products[product_id])
            print("Product added to cart!")
        else:
            print("Product not found.")

    elif choice == "3":
        print("\n===== Your Cart =====")

        if len(cart) == 0:
            print("Cart is empty.")
        else:
            total = 0

            for product in cart:
                print(product["name"], "- ₹", product["price"])
                total += product["price"]

            print("Total: ₹", total)

    elif choice == "4":
        print("\n===== Remove Product =====")

        if len(cart) == 0:
            print("Cart is empty.")
        else:
            name = input("Enter product name to remove: ")

            for product in cart:
                if product["name"].lower() == name.lower():
                    cart.remove(product)
                    print("Product removed from cart!")
                    break
            else:
                print("Product not found in cart.")

    elif choice == "5":
        print("Thank you for shopping!")
        break

    else:
        print("Invalid choice. Please try again.")