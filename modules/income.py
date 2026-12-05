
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
    
    userSalary = input_utils.askValue("Please enter your hourly wage: ")
    budget["income"] = userSalary
          
    userSalary = budget["income"]
    newSalary = budget["income"]

                
#demand hours per week
    while True:
        try:
            workLoad = float(input("How many hours do you work per week? (For example: 50 )"))
        except ValueError:
            print("Error: Please enter a number between 0 and 168.")
            continue
            
                   
        if workLoad < 0 or workLoad > 168:
            print("Error: Please enter a number between 0 and 168.")
            
                
        elif workLoad > 0 or workLoad <= 168:
            break
            
    budget["income"] = userSalary
    
    return budget,newSalary, workLoad






#Check if salary exist / demand new
#ADDINCOME restrcit input
def addMontly(budget):

    if budget["income"] is None:
            userSalary = input_utils.askValue("Please enter your monthly salary: ")
            budget["income"] = userSalary
            
    else:   
        userSalary= budget["income"]

#Salary edit

    newSalary = budget["income"]
    oldWorkload = budget.get("workLoad")
    while True:
        awnser = input (f"Do you want to edit your existing Salary of: {userSalary}? y/n:")
        if awnser.lower() == "y":

            newSalary = input_utils.askValue("Please enter your new salary:")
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
            print("Error: Please enter a number between 0 and 100.")
            continue
        
        if workLoad < 0 or workLoad > 100:
            print("Error: Please enter a number between 0 and 100.")
        
        
        elif workLoad > 0 or workLoad <100:
            break
    
    budget["income"] = newSalary
    return budget, newSalary, workLoad
    
    
    #Calculation salary to workload to get 100% Salary
def CalcWorkload(workLoad,newSalary,userSalary,answer):
    if answer.lower() == "m":
        workdLoad100 = workLoad / 100
        salary100 = newSalary / workdLoad100
        
        print("New Income of CHF",newSalary)
              
        print("your full-timne salary (100%) would be",salary100)
        
    elif answer.lower() == "h":
            monthlySalary = userSalary * workLoad * 52 / 12
            print("Your Monthly salary is: CHF", round(monthlySalary, 2))
            return monthlySalary
        
    

    