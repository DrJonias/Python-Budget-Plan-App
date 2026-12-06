
from modules import input_utils

#ask if hourly wage or fixed income
def addIncome(budget):
    answer = input_utils.askWM("is your income calcuated hourly (h) or monthly (m)  ")
      
    if answer.lower() == "h":
        budget, userSalary, workLoad = addWage(budget)
        budget["income"]= CalcWorkload(workLoad, None, userSalary, answer)

    elif answer.lower() == "m":
        budget, newSalary, workLoad = addMontly(budget)
        CalcWorkload(workLoad, newSalary, None, answer)
    else:
        print("something went wrong, nothing happend")
    
    return budget

#code for weekly wage
    
def addWage(budget):
    userSalary = budget.get("hourlyWage")
    
    if userSalary is None:
        userSalary = input_utils.askValue("Please enter your hourly wage: ")
        
    else:
        answer = input(f"Do you want to change your hourly wage of CHF {userSalary}? y/n: ")
        if answer.lower() =="y":
            userSalary = input_utils.askValue("Please enter your new hourly wage: ")
            
    while userSalary <= 0:
            print("Please enter a positive number.")
            userSalary = input_utils.askValue("Please enter your hourly wage: ")
    budget["income"] = userSalary
    budget["hourlyWage"] = userSalary
          
    userSalary = budget["income"]
    newSalary = budget["income"]

                
#demand hours per week
    while True:
        try:
            workLoad = float(input("How many hours do you work per week? (For example: 50 )"))
        except ValueError:
            print("Error: Please enter a number between 1 and 168.")
            continue
            
                   
        if workLoad < 1 or workLoad > 168:
            print("Error: Please enter a number between 1 and 168.")
            
                
        elif workLoad > 0 or workLoad <= 168:
            break
            
    budget["income"] = userSalary
    budget["workLoad"] = workLoad
    
    return budget, newSalary, workLoad






#Check if salary exist / demand new
#ADDINCOME restrcit input
def addMontly(budget):

    if budget["income"] is None:
            userSalary = input_utils.askValue("Please enter your monthly salary: ")
            while userSalary <= 0:
                print("Please enter a positive number.")
                userSalary = input_utils.askValue("Please enter your full-time (100%) monthly salary: ")
            budget["income"] = userSalary
            
    else:   
        userSalary= budget["income"]

#Salary edit

    newSalary = budget["income"]
    
    while True:
        awnser = input (f"Do you want to edit your existing Salary of: {userSalary}? y/n:")
        if awnser.lower() == "y":

            newSalary = input_utils.askValue("Please enter your new full-time (100%) salary:")
            while newSalary <= 0:
                print("Please enter a positive number.")
                newSalary = input_utils.askValue("Please enter your new full-time (100%) salary:")
            break

        
        elif awnser.lower() == "n":
            break

        else :
            print("Error: Please enter y or n") 
#Workload Input 
    while True: 
        try:
            workLoad = float(input("What's your workload percentage? (For example: 80)"))
        except ValueError:
            print("Error: Please enter a number between 1 and 100.")
            continue
        
        if workLoad < 1 or workLoad > 100:
            print("Error: Please enter a number between 1 and 100.")
        
        
        elif workLoad > 0 or workLoad <100:
            break
    
    budget["income"] = newSalary
    return budget, newSalary, workLoad
    
    
    #Calculation salary to workload to get 100% Salary
def CalcWorkload(workLoad,newSalary,userSalary,answer):
    if answer.lower() == "m":
        monthlySalary = newSalary * workLoad / 100
        
        print(f"Monthly salary: CHF {monthlySalary:,.2f}".replace(",", "'"))
        return monthlySalary
        
    elif answer.lower() == "h":
            monthlySalary = userSalary * workLoad * 52 / 12
            
            print(f"Monthly salary: CHF {monthlySalary:,.2f}".replace(",", "'"))
            return monthlySalary
        
    

    