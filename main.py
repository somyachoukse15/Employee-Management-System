def main():
    greet()
    while True:
        option=int(input("Enter your choice between 1 to 5 : "))
        if option==1:
            see_employee_details()
        elif option==2:
            add_employee_details()
        elif option==3:
            update_employee_details()
        elif option==4:
            remove_employee_details()
        elif option==5:
            print("Exiting the program. Good bye!") 
        else:
            print("Invalid option!! Please select a valid option from the menu")
            
def see_employee_details():
    with open("employee.txt","r") as file:
        employees=file.readlines()
        if not employees:
            print("No employee detail found")
        else:
            print("Employee details")
            for employee in employees:
                print(employee.strip())
                
def add_employee_details():
    name=input("Enter employee name here:")
    designation=input("Enter employee's designation here:")
    salary=input("Enter employee's monthly salary here:")
    experience=input("Enter number of experienced years here:")
    
    with open("employee.txt","a") as file:
        file.write(f"{name},{designation},{salary},{experience}\n")
        
def update_employee_details():
    name_new_details=input("Enter name of the employee whose details you want to update : ")
    new_details=[]
    with open("employee.txt","r") as file:
        employees=file.readlines()
        found=-1
        for employee in employees:
            name=employee.split(",")[0]
            if name_new_details==name:
                found=True 
                new_data=new_details_from_user()
                new_details.append(new_data)
            else:
                new_details.append(employees)
            
            if found==-1:
                print("Employee not found")
            else:
                with open("employee.txt","w") as file:
                    file.writelines(new_details)
                    print(new_details)
                    print("Data has been updated successfully")
                    
def new_details_from_user():
    updated_name=input("Enter employee's updated name : ")
    updated_desination=input("Enter employess's updated designation : ")
    updated_salary=input("Enter employee's updated salary : ")
    updated_experience=input("Updates the number of experienced year : ")
    new_details=f"{updated_name},{updated_desination},{updated_salary},{updated_experience}\n"
    
    return new_details
    
def remove_employee_details():
    remove_name=input("Enter the name of employee you want to remove: ")
    new_details=[]
    with open("employee.txt","r") as file:
        employees=file.readlines()
        found=False
        for employee in employees:
            name = employee.split(",")[0]
            if remove_name!=name:
                new_details.append(employee)
            else: 
                found=True
        if found!=True:
            print("Employee not found")
        else:
            with open("employee.txt","w") as file:
                    file.writelines(new_details)
                    print(new_details)
                    print("Employee's name has been succesfully removed")
           
    
def greet():
    print("WELCOME TO THE EMPLOYEE MANAGEMENT SYSTEM")
    print("Press 1 to see employee details")
    print("Press 2 to add employee details")
    print("Press 3 to update employee details")
    print("Press 4 to remove employee details")
    print("Press 5 to exit")
    
if __name__=="__main__":
        main()
