from fpdf import FPDF


#returns the monthly amount of an item ("y" gets divided by 12)
def toMonthly(item):
    if item["interval"] == "y":
        return item["value"] / 12
    return item["value"]

#prints the overview
#Name is at least 15 character wide and left bound.
#Category is at least 12 characters wide and left bound.
#Value is at least 10 characters wiede and right bound.
#Interval is at least 8 character wide and right bound.
def showOverview(budget):
    line = "+" + "-" * 17 + "+" + "-" * 12 + "+" + "-" * 12 + "+"

    categories = {item["category"].strip().capitalize() for item in budget["items"]}


    print(line)
    print(f"| {'Name':<15} | {'Monthly':>10} | {'Yearly':<10} |")
    print(line)

    #calculate the total of every category
    categoryTotals = {}
    for category in categories:
        categoryTotal = 0
        for item in budget["items"]:
            if item["category"].strip().capitalize() == category:
                categoryTotal += toMonthly(item)
        categoryTotals[category] = categoryTotal

    #sort categories: highest total first, if same total alphabetically
    sortedCategories = sorted(categoryTotals, key=lambda category: (-round(categoryTotals[category], 2), category))

    total = 0
    for category in sortedCategories:
        categoryTotal = categoryTotals[category]
        total += categoryTotal

        #print category with its total (bold)
        print(line)
        print(f"| \033[1m{category:<15}\033[0m | \033[1m{categoryTotal:>10.2f}\033[0m | \033[1m{categoryTotal*12:>10.2f}\033[0m |")
        print(line)

        #collect all items of this category
        categoryItems = []
        for item in budget["items"]:
            if item["category"].strip().capitalize() == category:
                categoryItems.append(item)

        #sort items: highest amount first, if same amount alphabetically
        sortedItems = sorted(categoryItems, key=lambda item: (-round(toMonthly(item), 2), item["name"].lower()))

        #print items of this category
        for item in sortedItems:
            monthly = toMonthly(item)
            print(f"| {item['name']:<15} | {monthly:>10.2f} | {monthly*12:>10.2f} |")
        print(line)

    #print total
    print(line)
    print(f"| {'Total':<15} | {total:>10.2f} | {total*12:>10.2f} |")
    print(line)

    #print remaining budget
    print()
    print(line)
    print(f"| {"Income Calculation":^41} |")
    print(line)
    
    if budget["income"] == None:
        print(f"| {"No income given":^41} |")
    else:
        print(f"| {'Income':<15} | {budget["income"]:>10.2f} | {budget["income"]*12:>10.2f} |")
        print(f"| {'Expenses':<15} | {total:>10.2f} | {total*12:>10.2f} |")
        print(f"| {'Remaining':<15} | {budget["income"]-total:>10.2f} | {(budget["income"]-total)*12:>10.2f} |")
        print(line)
              


def exportAsPDF(budget):
    #create PDF
    pdf = FPDF()
    #add page to PDF
    pdf.add_page()

    #add title
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(0, 12, "Budget Overview", new_x="LMARGIN", new_y="NEXT")

    #add header
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(80, 8, "Name", border=1)
    pdf.cell(40, 8, "Monthly", border=1, align="R")
    pdf.cell(40, 8, "Yearly", border=1, align="R", new_x="LMARGIN", new_y="NEXT")

    #get categories
    categories = {item["category"].strip().capitalize() for item in budget["items"]}

    #calculate the total of every category
    categoryTotals = {}
    for category in categories:
        categoryTotal = 0
        for item in budget["items"]:
            if item["category"].strip().capitalize() == category:
                categoryTotal += toMonthly(item)
        categoryTotals[category] = categoryTotal

    #sort categories: highest total first, if same total alphabetically
    sortedCategories = sorted(categoryTotals, key=lambda category: (-round(categoryTotals[category], 2), category))

    total = 0
    for category in sortedCategories:
        categoryTotal = categoryTotals[category]
        total += categoryTotal

        #make header bold
        pdf.set_font("Helvetica", "B", 10)
        pdf.cell(80, 8, category, border=1)
        pdf.cell(40, 8, f"{categoryTotal:.2f}", border=1, align="R")
        pdf.cell(40, 8, f"{categoryTotal * 12:.2f}", border=1, align="R", new_x="LMARGIN", new_y="NEXT")

        #collect all items of this category
        categoryItems = []
        for item in budget["items"]:
            if item["category"].strip().capitalize() == category:
                categoryItems.append(item)

        #sort items: highest amount first, if same amount alphabetically
        sortedItems = sorted(categoryItems, key=lambda item: (-round(toMonthly(item), 2), item["name"].lower()))

        #add data to table
        pdf.set_font("Helvetica", "", 10)
        for item in sortedItems:
            monthly = toMonthly(item)
            pdf.cell(80, 8, item["name"], border=1)
            pdf.cell(40, 8, f"{monthly:.2f}", border=1, align="R")
            pdf.cell(40, 8, f"{monthly * 12:.2f}", border=1, align="R", new_x="LMARGIN", new_y="NEXT")
            
    #add total
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(80, 8, "Total", border=1)
    pdf.cell(40, 8, f"{total:.2f}", border=1, align="R")
    pdf.cell(40, 8, f"{total * 12:.2f}", border=1, align="R", new_x="LMARGIN", new_y="NEXT")

    #claculating and showing remaining budget
    pdf.ln(8)
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 10, "Income Calculation", new_x="LMARGIN", new_y="NEXT")

    if budget["income"] is None:
        pdf.set_font("Helvetica", "", 10)
        pdf.cell(160, 8, "No income given", border=1, align="C", new_x="LMARGIN", new_y="NEXT")
    else:
        remaining = budget["income"] - total

        pdf.set_font("Helvetica", "", 10)
        pdf.cell(80, 8, "Income", border=1)
        pdf.cell(40, 8, f"{budget['income']:.2f}", border=1, align="R")
        pdf.cell(40, 8, f"{budget['income'] * 12:.2f}", border=1, align="R", new_x="LMARGIN", new_y="NEXT")

        pdf.cell(80, 8, "Expenses", border=1)
        pdf.cell(40, 8, f"{total:.2f}", border=1, align="R")
        pdf.cell(40, 8, f"{total * 12:.2f}", border=1, align="R", new_x="LMARGIN", new_y="NEXT")

        pdf.set_font("Helvetica", "B", 10)
        pdf.cell(80, 8, "Remaining", border=1)
        pdf.cell(40, 8, f"{remaining:.2f}", border=1, align="R")
        pdf.cell(40, 8, f"{remaining * 12:.2f}", border=1, align="R", new_x="LMARGIN", new_y="NEXT")

    #save pdf
    pdf.output("budget_overview.pdf")
    print("PDF saved as budget_overview.pdf")