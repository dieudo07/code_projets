# ==============================================================================
# 1. DATA DESIGN : Initialization of records array
# ==============================================================================
# Each element is a dictionary (Record) representing a medicine.
# The array regroups exactly your 5 test data.
pharmacy_stock = [
    {"id": 101, "name": "Paracetamol", "quantity": 50, "price": 500},
    {"id": 102, "name": "Amoxicillin", "quantity": 12, "price": 2500},
    {"id": 103, "name": "Artesunate", "quantity": 25, "price": 1800},
    {"id": 104, "name": "Ibuprofen", "quantity": 8, "price": 900},
    {"id": 105, "name": "Vitamin C", "quantity": 30, "price": 400}
]


# ==============================================================================
# 2. MANAGEMENT FUNCTIONS (Single task, Loops and Conditions)
# ==============================================================================

def sell_medicine(array, searched_name, requested_quantity):
    """
    Task: Manage the sale of a medicine by updating its stock.
    Control flow: Uses a 'for' loop and 'if/else' conditions.
    """
    for product in array:
        # .lower() allows us to not be blocked by uppercase/lowercase
        if product["name"].lower() == searched_name.lower():
            # Condition to check available stock
            if product["quantity"] >= requested_quantity:
                product["quantity"] -= requested_quantity
                print(f"✅ SALE SUCCESSFUL: {requested_quantity} box(es) of {product['name']} sold.")
                print(f"   New stock for this product: {product['quantity']}")
            else:
                print(f"❌ FAILURE: Insufficient stock for {product['name']}. Remaining: {product['quantity']}.")
            return # Exit the function as soon as the product is processed
            
    print(f"⚠️ ERROR: The medicine '{searched_name}' does not exist in the pharmacy.")


def calculate_total_value(array):
    """
    Task: Calculate and display the total financial value of the stock.
    Control flow: 'for' loop to accumulate prices.
    """
    total_general = 0
    print("\n--- FINANCIAL STATUS OF STOCK ---")
    for product in array:
        product_value = product["quantity"] * product["price"]
        print(f"• {product['name']} : {product['quantity']} boxes x {product['price']} FCFA = {product_value} FCFA")
        total_general += product_value
    print(f"👉 Total value of pharmacy stock: {total_general} FCFA\n")


# ==============================================================================
# 3. LINEAR SEARCH FUNCTION (Requirement n°4)
# ==============================================================================
def search_medicine_linear(array, searched_name):
    """
    Task: Search for a medicine by its name (sequential traversal).
    """
    for product in array:
        if product["name"].lower() == searched_name.lower():
            return product  # Returns the complete record if found
    return None  # Returns None if product does not exist


# ==============================================================================
# 4. BUBBLE SORT FUNCTION (Requirement n°5)
# ==============================================================================
def bubble_sort_quantity(array):
    """
    Task: Sort the array in place by increasing quantity.
    Control flow: Two nested loops and a swap condition.
    """
    n = len(array)
    # Outer loop to repeat passes
    for i in range(n):
        # Inner loop to compare adjacent elements
        for j in range(0, n - i - 1):
            # Condition: If current element is greater than next, swap
            if array[j]["quantity"] > array[j + 1]["quantity"]:
                # Python syntax to swap two variables cleanly: (A, B = B, A)
                array[j], array[j + 1] = array[j + 1], array[j]


# ==============================================================================
# 5. FUNCTION TO DISPLAY AVAILABLE MEDICINES
# ==============================================================================
def display_medicines(array):
    """Displays the list of all available medicines"""
    print("\n--- AVAILABLE MEDICINES ---")
    for i, product in enumerate(array, 1):
        print(f"{i}. {product['name']:<15} | ID: {product['id']} | Stock: {product['quantity']} | Price: {product['price']} FCFA")


# ==============================================================================
# 6. ADD / REMOVE PRODUCT FUNCTIONS
# ==============================================================================
def add_medicine(stock):
    """Add a new medicine to the stock after user input."""
    try:
        product_id = int(input("Enter the product ID (number): ").strip())
    except ValueError:
        print("❌ Invalid ID. Operation cancelled.")
        return

    name = input("Enter the medicine name: ").strip()
    if not name:
        print("❌ Empty name. Operation cancelled.")
        return

    for item in stock:
        if item["id"] == product_id or item["name"].lower() == name.lower():
            print("❌ A product with this name or ID already exists.")
            return

    try:
        quantity = int(input("Initial quantity: ").strip())
        price = int(input("Unit price (FCFA): ").strip())
    except ValueError:
        print("❌ Invalid quantity or price. Operation cancelled.")
        return

    stock.append({"id": product_id, "name": name, "quantity": quantity, "price": price})
    print(f"✅ Product '{name}' added successfully.")


def remove_medicine(stock):
    """Remove a medicine from stock by name or ID."""
    if not stock:
        print("⚠️ Stock is empty.")
        return

    display_medicines(stock)
    key = input("Enter the name or ID of the product to remove: ").strip()

    target = None
    try:
        target_id = int(key)
        for item in stock:
            if item["id"] == target_id:
                target = item
                break
    except ValueError:
        for item in stock:
            if item["name"].lower() == key.lower():
                target = item
                break

    if target:
        stock.remove(target)
        print(f"✅ Product '{target['name']}' (ID: {target['id']}) removed.")
    else:
        print("❌ Product not found. No deletion performed.")


# ==============================================================================
# 7. INTERACTIVE MENU TO SIMULATE SALES
# ==============================================================================
def simulation_menu():
    """Interactive menu to test sales and operations"""
    while True:
        print("\n" + "="*50)
        print("📦 PHARMACY MANAGEMENT SYSTEM")
        print("="*50)
        print("1️⃣  - Sell a medicine")
        print("2️⃣  - Display current stock")
        print("3️⃣  - Search for a medicine")
        print("4️⃣  - View total stock value")
        print("5️⃣  - Sort stock by quantity")
        print("6️⃣  - Reset stock")
        print("7️⃣  - Add a product")
        print("8️⃣  - Remove a product")
        print("0️⃣  - Exit")
        print("="*50)
        
        choice = input("Choose an option (0-8): ").strip()
        
        if choice == "1":
            # Sell a medicine
            display_medicines(pharmacy_stock)
            name = input("\n🔍 Enter the name of the medicine to sell: ").strip()
            try:
                quantity = int(input("📊 Quantity to sell: "))
                if quantity > 0:
                    sell_medicine(pharmacy_stock, name, quantity)
                else:
                    print("❌ Quantity must be positive!")
            except ValueError:
                print("❌ Please enter a valid number!")
        
        elif choice == "2":
            # Display stock
            print("\n=== CURRENT STOCK STATUS ===")
            for p in pharmacy_stock:
                print(f"ID: {p['id']} | {p['name']:<15} | Quantity: {p['quantity']:<3} | Price: {p['price']} FCFA")
        
        elif choice == "3":
            # Search for a medicine
            display_medicines(pharmacy_stock)
            name = input("\n🔍 Enter the name of the medicine to search: ").strip()
            result = search_medicine_linear(pharmacy_stock, name)
            if result:
                print(f"✅ Found! Details: {result}")
            else:
                print(f"❌ The medicine '{name}' does not exist.")
        
        elif choice == "4":
            # Total stock value
            calculate_total_value(pharmacy_stock)
        
        elif choice == "5":
            # Sort by quantity
            print("🔄 Sorting in progress...")
            bubble_sort_quantity(pharmacy_stock)
            print("\n=== STOCK SORTED BY QUANTITY (INCREASING) ===")
            for p in pharmacy_stock:
                print(f"ID: {p['id']} | {p['name']:<15} | Quantity: {p['quantity']:<3} | Price: {p['price']} FCFA")
        
        elif choice == "6":
            # Reset stock
            confirmation = input("⚠️  Are you sure you want to reset? (yes/no): ").lower()
            if confirmation == "yes":
                pharmacy_stock.clear()
                pharmacy_stock.extend([
                    {"id": 101, "name": "Paracetamol", "quantity": 50, "price": 500},
                    {"id": 102, "name": "Amoxicillin", "quantity": 12, "price": 2500},
                    {"id": 103, "name": "Artesunate", "quantity": 25, "price": 1800},
                    {"id": 104, "name": "Ibuprofen", "quantity": 8, "price": 900},
                    {"id": 105, "name": "Vitamin C", "quantity": 30, "price": 400}
                ])
                print("✅ Stock reset!")
        
        elif choice == "7":
            # Add a product
            add_medicine(pharmacy_stock)
        
        elif choice == "8":
            # Remove a product
            remove_medicine(pharmacy_stock)
        
        elif choice == "0":
            print("\n👋 Goodbye! Closing program...")
            break
        
        else:
            print("❌ Invalid option! Please choose between 0 and 8.")


# ==============================================================================
# 7. DEMONSTRATION / TEST SCRIPT
# ==============================================================================
if __name__ == "__main__":
    print("🎯 Welcome to the pharmacy sales simulator!")
    simulation_menu()
