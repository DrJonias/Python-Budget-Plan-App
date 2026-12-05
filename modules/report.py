from fpdf import FPDF
import os
from datetime import date

#returns the monthly amount of an item ("y" gets divided by 12)
def toMonthly(item):
    if item["interval"] == "y":
        return item["value"] / 12
    return item["value"]

#formats an amount in swiss format, e.g. 1600 -> 1'600.00
def formatAmount(amount):
    return f"{amount:,.2f}".replace(",", "'")

#prints the overview
#Name is at least 15 character wide and left bound.
#Category is at least 12 characters wide and left bound.
#Value is at least 10 characters wiede and right bound.
#Interval is at least 8 character wide and right bound.
def showOverview(budget):

    if not budget["items"]:
        print("No expenses recorded yet. Add items first.")
        return

    line = "+" + "-" * 25 + "+" + "-" * 12 + "+" + "-" * 12 + "+"

    categories = {item["category"].strip().capitalize() for item in budget["items"]}


    print(line)
    print(f"| {'Category / Item':<23} | {'Monthly':>10} | {'Yearly':>10} |")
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
        print(f"| \033[1m{category:<23}\033[0m | \033[1m{formatAmount(categoryTotal):>10}\033[0m | \033[1m{formatAmount(categoryTotal*12):>10}\033[0m |")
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
            print(f"| {item['name']:<23} | {formatAmount(monthly):>10} | {formatAmount(monthly*12):>10} |")
        print(line)

    #print total
    print(line)
    print(f"| {'Total':<23} | {formatAmount(total):>10} | {formatAmount(total*12):>10} |")
    print(line)

    #print remaining budget
    print()
    print(line)
    print(f"| {"Income Calculation":^49} |")
    print(line)

    #without income no remaining budget is calculated
    if budget["income"] is None:
        print(f"| {"No income recorded.":^49} |")
        print(line)
        print("No income recorded. Set an income to see your remaining budget.")
        return

    remaining = budget["income"] - total
    percent = total / budget["income"] * 100
    percentText = f"{percent:.1f} %"

    print(f"| {'Income':<23} | {formatAmount(budget["income"]):>10} | {formatAmount(budget["income"]*12):>10} |")
    print(f"| {'Expenses':<23} | {formatAmount(total):>10} | {formatAmount(total*12):>10} |")
    print(f"| {'Remaining':<23} | {formatAmount(remaining):>10} | {formatAmount(remaining*12):>10} |")
    print(f"| {'Expenses in % of income':<23} | {percentText:>10} | {'':>10} |")
    print(line)

    if round(remaining, 2) < 0:
        print(f"Warning: your expenses exceed your income by CHF {formatAmount(-remaining)}.")
    elif round(remaining, 2) == 0:
        print("No reserve left.")
              


def exportAsPDF(budget):

    if not budget["items"]:
        print("Nothing to export. Add items first.")
        return

    filename = f"budget_report_{date.today()}.pdf"

    alreadyExists = os.path.exists(filename)

    #create PDF
    pdf = FPDF()
    #add page to PDF
    pdf.add_page()

    #add title
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(0, 12, "Budget Overview", new_x="LMARGIN", new_y="NEXT")

    #add header
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(80, 8, "Category / Item", border=1)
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
        pdf.cell(40, 8, formatAmount(categoryTotal), border=1, align="R")
        pdf.cell(40, 8, formatAmount(categoryTotal * 12), border=1, align="R", new_x="LMARGIN", new_y="NEXT")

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
            pdf.cell(40, 8, formatAmount(monthly), border=1, align="R")
            pdf.cell(40, 8, formatAmount(monthly * 12), border=1, align="R", new_x="LMARGIN", new_y="NEXT")

    #add total
    pdf.set_font("Helvetica", "B", 10)
    pdf.cell(80, 8, "Total", border=1)
    pdf.cell(40, 8, formatAmount(total), border=1, align="R")
    pdf.cell(40, 8, formatAmount(total * 12), border=1, align="R", new_x="LMARGIN", new_y="NEXT")

        #claculating and showing remaining budget
    pdf.ln(8)
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 10, "Income Calculation", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 10)

    #without income no remaining budget is calculated
    if budget["income"] is None:
        pdf.cell(160, 8, "No income recorded. Set an income to see your remaining budget.", border=1, align="C", new_x="LMARGIN", new_y="NEXT")
    else:
        remaining = budget["income"] - total
        percent = total / budget["income"] * 100

        pdf.cell(80, 8, "Income", border=1)
        pdf.cell(40, 8, formatAmount(budget["income"]), border=1, align="R")
        pdf.cell(40, 8, formatAmount(budget["income"] * 12), border=1, align="R", new_x="LMARGIN", new_y="NEXT")

        pdf.cell(80, 8, "Expenses", border=1)
        pdf.cell(40, 8, formatAmount(total), border=1, align="R")
        pdf.cell(40, 8, formatAmount(total * 12), border=1, align="R", new_x="LMARGIN", new_y="NEXT")

        pdf.set_font("Helvetica", "B", 10)
        pdf.cell(80, 8, "Remaining", border=1)
        pdf.cell(40, 8, formatAmount(remaining), border=1, align="R")
        pdf.cell(40, 8, formatAmount(remaining * 12), border=1, align="R", new_x="LMARGIN", new_y="NEXT")

        pdf.set_font("Helvetica", "", 10)
        pdf.cell(80, 8, "Expenses in % of income", border=1)
        pdf.cell(40, 8, f"{percent:.1f} %", border=1, align="R")
        pdf.cell(40, 8, "", border=1, new_x="LMARGIN", new_y="NEXT")

        pdf.ln(4)
        if round(remaining, 2) < 0:
            pdf.set_font("Helvetica", "B", 10)
            pdf.cell(0, 8, f"Warning: your expenses exceed your income by CHF {formatAmount(-remaining)}.", new_x="LMARGIN", new_y="NEXT")
        elif round(remaining, 2) == 0:
            pdf.cell(0, 8, "No reserve left.", new_x="LMARGIN", new_y="NEXT")

    #save pdf
    try:
        pdf.output(filename)
    except OSError:
        print(f"Error: {filename} could not be saved.")
        return

    if alreadyExists:
        print(f"Report saved as {filename} (existing file overwritten)")
    else:
        print(f"Report saved as {filename}")