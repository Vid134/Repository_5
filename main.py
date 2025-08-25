#Question1 --------> Bank Account

#Base Class for Bank Accounts
class BankAccount:   #BankAccount class has account num and balance
    def __init__(self,account_number,balance=0):
#Encapsulation: Protecting balance using underscore (_balance) (balance is not meant to be chnaged directly)
         self.account_number = account_number
         self._balance = balance

 #Method to deposit money
    def deposit(self, amount):
     if amount > 0:
          self._balance += amount 
          print(f"Deposited {amount}. New Balance = {self._balance}")  
     else:
          print("wrong!Deposit amount must be positive")

#Method to withdraw money
    def withdraw(self, amount):
     if amount <= self._balance:
        self._balance -= amount
        print(f"withdrawn {amount}. Remaining Balance = {self._balance}")
     else:
        print("Insufficient balance!")


#Method to display balance
    def get_balance(self):
     return self._balance

#Now lets know the Savings account

#Subclass : Savings Account(inherits everything from bank account)

class SavingsAccount(BankAccount):

    def __init__(self, account_number, balance=0, interest_rate=0.05):
        super().__init__(account_number, balance)
        self.interest_rate = interest_rate

#Method to calculate and add interest (interest calculation with add_interest())

    def add_interest(self): #interest calculation with add_interest()
     interest = self._balance * self.interest_rate
     self._balance += interest
     print(f" Interest added; {interest}. New Balance = {self._balance}") #to print the interest and the new balance


#Subclass: Current account (Inherits from bank account also enforces minimum balance rule when withdrawing money)

class CurrentAccount(BankAccount):
    def __init__(self, account_number, balance=0,min_balance=500):
        super().__init__(account_number, balance)
        self.min_balance = min_balance
        
#Overriding withdraw method to enforce minimum balance rule

    def withdraw(self,amount):
     if self._balance - amount >= self.min_balance:
        self._balance -= amount
        print(f" Withdrawn {amount}. Remaining Balance = {self._balance}") #to print amount withdrwal and checks the balance
     else:
        print("Cannot withdraw! Minimum balance requirement not met.")#to print no sufficient balance if theres no amount left
        
#Create a saving account

savings = SavingsAccount("SA123" ,1000)
savings.deposit(500) #add money
savings.add_interest() #add interest
savings.withdraw(300) #withdraw money
print("Final Balance in Savings:", savings.get_balance())

print("-" * 50)

#Create a current account

current = CurrentAccount("CA456",2000,min_balance=1000)
current.withdraw(500) #Allowed,still above minimum balance
current.withdraw(700) #not allowed ,would go below min balance
print("Final Balance in current:", current.get_balance())
#to print the balance amount left in current account



#Question2 -------> Employee management

#Base class
class Employee: #Employee base class with name and salary
    def __init__(self, name,base_salary):
       self.name = name
       self.base_salary = base_salary

    def calculate_salary(self):
       
 #generic placeholder method(to be overridden in subclasses)   
         return self.base_salary

# Regular Employee --> gets bonus
class RegularEmployee(Employee):
    def __init__(self,name,base_salary,bonus = 2000):
       super().__init__(name, base_salary)
       self.bonus = bonus


    def calculate_salary(self): #override calculate_salary(self) to check the bonus
       return self.base_salary + self.bonus
    
#Contract Employee --> paid per hour

class ContractEmployee(Employee): #overrides to calculate salary based on hours worked
    def __init__(self,name,hourly_rate,hours_worked):
       super().__init__(name,hourly_rate * hours_worked)
       self.hourly_rate = hourly_rate
       self.hours_worked = hours_worked

    def calculate_salary(self):
       return self.hourly_rate * self.hours_worked
    
#Manager --> gets base salary + allowance
class Manager(Employee): #overrides to add allowance
    def __init__(self,name,base_salary,allowance=5000):
       super().__init__(name,base_salary)
       self.allowance = allowance

    def calculate_salary(self):
       return self.base_salary + self.allowance

#Demonstration
employees =[
   RegularEmployee("Abhi",30000),
   ContractEmployee("Nithin",hourly_rate=500,hours_worked=40),
   Manager("Ganan",60000)
]  

for emp in employees:
   print(f"{emp.name}'s Salary: {emp.calculate_salary()}")
#to print the employee name and their salary


#Question3 ----> Vehicle Rental
#Base class
class Vehicle: #base class with rental calculation
   def __init__(self,modelname,rental_rate):
      self.model = modelname
      self.rental_rate = rental_rate

   def calculate_rental(self,days):
      return self.rental_rate * days
   
#Car ---> extra insurance fee
class Car(Vehicle):
   def __init__(self,modelname,rental_rate, insurance_fee=500):
      super().__init__(modelname,rental_rate)
      self.insurance_fee = insurance_fee

   def calculate_rental(self,days):
      return (self.rental_rate * days) + self.insurance_fee 
   
#Bike--> Discount on long rentals
class Bike(Vehicle):
   def __init__(self,modelname,rental_rate,discount_rate=0.1):
      super().__init__(modelname,rental_rate)
      self.discount_rate = discount_rate

   def calculate_rental(self,days):
      total = self.rental_rate * days
      if days > 7:
         total -= total * self.discount_rate
      return total
   
#Truck--> Extra charges for heavy load
class Truck(Vehicle):
   def __init__(self,modelname,rental_rate,load_charge=2000):
      super().__init__(modelname,rental_rate)
      self.load_charge = load_charge

   def calculate_rental(self,days):
      return(self.rental_rate * days) + self.load_charge
   
#Demonstration
vehicles = [
   Car("Sedan",2000),
   Bike("Royal enfield",800),
   Truck("Jcb Truck",5000)
]

days_list = [3,10,5]

for v,days in zip(vehicles,days_list):
   print(f"{v.model} rental for {days} days = {v.calculate_rental(days)}") 
   #to print the vehicle model and the rental days
   