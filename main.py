from modules import items, income, input_utils, storage, report

#budget stores all items and the income
#items is a list of dictionaries.
#example of an item: {"name": "Rent", "category": "Housing", "value": 1200, "interval": "m"}
budget = {
    "items": [],
    "income": None,
}

#The main menu cylce
def main(message):
    option = input(f"""
        Welcome to the Budget Plan
        
        {message}

        1) Overview
        2) add item
        3) edit item
        4) delete item
        5) add or edit income
        6) export as pdf
        7) save
        8) exit
        """)

    match(option):

        #show overview
        case "1":
            report.showOverview(budget)
            input("press Enter to return to main menu")
            main("What do you want to do?")

        #add item
        case "2":
            items.addItem(budget)

            #restart the main menu cycle
            main("""
            Position added
            What do you want to do?
            """)

        #edit item 
        case "3":
            items.editItem(budget)

            #restart the main menu cycle
            main("""
            Position edited
            What do you want to do?
            """)

        #delete item
        case "4":
            items.deleteItem(budget)

            #restart the main menu cycle
            main("""
            Position deleted
            What do you want to do?
            """)

        #add or edit income
        case "5":
            income.addIncome(budget)
            main("""
                Income updated
                What do you want to do?
                """)

        #export as pdf
        case "6":
            report.exportAsPDF(budget)
            main("""
                PDF files saved in project folder.
                What do you want to do?
                """)

        #save
        case "7":
            storage.saveBudgetToJson(budget)
            main("""
                Budget saved
                What do you want to do?
                """)

        #exit
        case "8":   
            print("closing")

        #every other input
        case _:
            #restart main menu cycle
            main("""
            Error - Invalid input
            What do you want to do?
            """)

#start of script
# budget gets loaded from file
storage.loadBudgetFromJson(budget)

#Start the main menu circle
main("What do you want to do?")

