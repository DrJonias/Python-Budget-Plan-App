from ast import While

from modules import input_utils

# US1 Add items
def addItem(budget):
    count = 0

    while True:

        # Ask for the name
        while True:
                name = input("What is the item called? ").strip()

                if name:
                    break

                print("Name must not be empty.")

        # Ask for the category
        category = input("What is the category? ").strip().capitalize()

        if not category:
                category = "Miscellaneous"

        # Ask for the amount
        while True:
                value_input = input("What is the amount? ").strip()

                if "," in value_input:
                    print("Please use a dot as decimal separator (e.g. 1450.50).")
                    continue

                try:
                    value = float(value_input)

                    if 0 < value < float("inf"):
                        break

                except ValueError:
                    pass

                print("Please enter a positive number.")

        # Ask for the interval
        while True:
                interval = input("Interval [m]onthly / [y]early: ").strip().lower()

                if interval in ["m", "y"]:
                    break

                print("Please enter m or y.")

        # Save item
        item = {
                "name": name,
                "category": category,
                "value": value,
                "interval": interval
            }

        budget["items"].append(item)
        count += 1

        print(f"{name} added.")

        # Add another item?
        while True:
            answer = input("Add another item? (y/n): ").strip().lower()

            if answer in ["y", "n"]:
                break

            print("Please enter y or n.")

        if answer == "n":
            print(f"{count} items added.")
            return
        
# US2 List and edit items
# List all items
def listItems(budget):
    for index, item in enumerate(budget["items"], start=1):

        amount = f"{item['value']:,.2f}".replace(",", "'")
        interval = "monthly" if item["interval"] == "m" else "yearly"

        print(f"{index}) {item['name']} - CHF {amount} - {item['category']} - {interval}")

# Select an item by its index
def selectItem(budget):
    total = len(budget["items"])

    while True:
        answer = input("Item number (Enter to cancel): ").strip()

        if answer == "":
            return None

        try:
            number = int(answer)

            if 1 <= number <= total:
                return number - 1

        except ValueError:
            pass

        print(f"Please enter a number between 1 and {total}.")

# Edit an item
def editItem(budget):

    while True:

        # Check if the list is empty
        if not budget["items"]:
            print("No items recorded yet.")
            return

        # Display items
        print("\n--- Current Items ---")
        listItems(budget)

        # Select item
        index = selectItem(budget)

        if index is None:
            return

        item = budget["items"][index]

        print(f"\nEditing {item['name']}")
        print("Press Enter to keep the current value.")

        # Edit name
        name = input(f"New name [{item['name']}]: ").strip()

        if name:
            item["name"] = name

        # Edit category
        category = input(f"New category [{item['category']}]: ").strip()

        if category:
            item["category"] = category.capitalize()

        # Edit amount
        while True:
            answer = input(f"New amount [{item['value']:.2f}]: ").strip()

            if answer == "":
                break

            if "," in answer:
                print("Please use a dot as decimal separator (e.g. 1450.50).")
                continue

            try:
                value = float(answer)

                if 0 < value < float("inf"):
                    item["value"] = value
                    break

            except ValueError:
                pass

            print("Please enter a positive number.")

        # Edit interval
        while True:
            interval = input(f"New interval [m/y] [{item['interval']}]: ").strip().lower()

            if interval == "":
                break

            if interval in ["m", "y"]:
                item["interval"] = interval
                break

            print("Please enter m or y.")

        print("Item updated successfully!")

        # Edit another item?
        while True:
            answer = input("Edit another item? (y/n): ").strip().lower()

            if answer in ["y", "n"]:
                break

            print("Please enter y or n.")

        if answer == "n":
            return

# US3 Delete items
def deleteItem(budget):

    while True:

        # Check if the list is empty
        if not budget["items"]:
            print("No items to delete.")
            return

        # Display items
        print("\n--- Current Items ---")
        listItems(budget)

        # Select item
        index = selectItem(budget)

        if index is None:
            return

        item = budget["items"][index]

        # Ask for confirmation
        while True:
            answer = input(f"Delete {item['name']}? (y/n): ").strip().lower()

            if answer in ["y", "n"]:
                break

            print("Please enter y or n.")

        # Delete or cancel
        if answer == "y":
            budget["items"].pop(index)
            print(f"{item['name']} deleted.")

        else:
            print("Deletion cancelled.")

        # Check if there are items left
        if not budget["items"]:
            print("No more items to delete.")
            return

        # Delete another item?
        while True:
            answer = input("Delete another item? (y/n): ").strip().lower()

            if answer in ["y", "n"]:
                break

            print("Please enter y or n.")

        if answer == "n":
            return
    