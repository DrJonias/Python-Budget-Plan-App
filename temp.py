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
    #WORKLOAD Restrict str (error, couldnt convert to float)
        workLoad = float(input("What's your workload percentage? (For example: 80)"))
        
        if workLoad < 0 or workLoad > 100:
            print("Error: Please enter a number between 0 and 100.")
        
        elif workLoad ==str:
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
        
        print("New Income of CHF",newSalary,"saved.")
        print("Your full-time salary (100%) would be: CHF",salary100,)
        
    elif answer.lower() == "h":
            monthlySalary = userSalary * workLoad * 52 / 12
            print("Your Monthly salary is: CHF", round(monthlySalary, 2))
            return monthlySalary
