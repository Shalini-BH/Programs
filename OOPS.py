# Functions 

# Patient Temperature Checker:

def fever(temp):
    if temp > 35:
        print("you are having a fever")
    else:
        print("you are having normal temperature")

temp = int(input("enter the temperature of the patient"))
fever(temp)
    
    
#BMI Calculator (Health Check)
def BMI_calc(h,w):
    bmif = w / (h * h)
    return bmif
print(BMI_calc(165,58))


## Blood pressure calculator 
def blood_pressure(systolic, distolic):
    if systolic < 120 and distolic < 80:
        print("The blood pressure is normal")
    else:
        print("Consult Doctor")

A = int(input("enter the systolic "))
B = int(input("enter the Distolic "))
blood_pressure(A,B)


#Appointment Slot Availability
def appointment(slots):
    if slots > 0:
        print("the Slots are available")
    else:
        print("slots are not available")
        
print(appointment(-2))



#Oxygen Level Check (SpO₂)

def Oxy_level_check(A):
    if A >= 95:
        print("oxygen is normal")
    else:
        print("the oxygen need to be treated")

Oxy_level_check(105)



#Patient Eligibility for Discharge
def discharge_allowed(days_admitted, stable):
 if days_admitted >= 3 and stable:
     return "Discharge approved."
 else:
     return "Continue treatment."
print(discharge_allowed(4, True))

#Hospital Billing Amount
def hospital_bill(days, cost_per_day):
 return days * cost_per_day
print(hospital_bill(5, 2500))





# 29-12-2025

# WAP TO print Student Management System : Object are Created : what is the role of __init__ : 1st class Attribute 

class student:
    def __init__(self, name, rollno, grade):
        self.name = name
        self.rollno = rollno
        self.grade=grade

    def display(self):
        print(f"The name is : " + name + "Roll No: " + rollno +"the grade is " + grade )

Student1 = display("Naveen",34,5)
Student2 = display("ABC", 4, 3)

#Write a program to print Student management system 

class student:
    def __init__(self,name,grade,place):
        self.name=name
        self.grade=grade
        self.place=place

        print("Student name is " +name+ " ,grade : " +grade+ " ,place is : " +place)
s1=student("Abith","70%","BLORE")
s2=student("Anu","80%","LONDON")







# Student Management System

class Student:
    school_name = "GSS"

    def __init__(self, name, rollno, grade):
        self.name = name
        self.rollno = rollno
        self.grade = grade

    def display(self):
        print("School Name :", Student.school_name)
        print("Name        :", self.name)
        print("Roll No     :", self.rollno)
        print("Grade       :", self.grade)
        print("---------------------------")


student1 = Student("Naveen", 34, 5)
student2 = Student("ABC", 4, 3)

student1.display()
student2.display()

# Bank

class Bank_Account:
    def __init__(self, name, acc_no, balance_amt):
        self.name = name
        self.acc_no = acc_no
        self.balance_amt = balance_amt

    def display(self):
        print("Name:", self.name)
        print("Account Number:", self.acc_no)
        print("Balance Amount:", self.balance_amt)

    def withdrawal(self):
        withdrawal_amt = int(input("Enter the withdrawal amount: "))
        if withdrawal_amt > self.balance_amt:
            print("Insufficient balance. Withdrawal not possible.")
        else:
            self.balance_amt -= withdrawal_amt
            print("Withdrawal successful.")
            print("Remaining Balance:", self.balance_amt)


cust1 = Bank_Account("Bhaskar", 9021, 1000000)
cust2 = Bank_Account("Reshma", 8091, 1100000)

cust1.display()
cust1.withdrawal()

# Class :
class Parent:
    def __init__(self, fname, lname):
        self.fname = fname 
        self.lname = lname

    def printname(self):
        print(self.fname, self.lname)
        
class student(Parent):
    def __init__ (self, fname, lname):
        super().__init__(fname,lname)

    def Welcome(self):
        print("Welcome to the Institute")
        print("The First Name", self.fname)
        print("The Last Name", self.lname)

x = student("Shalini", "Shetty")
x.printname()
x.Welcome()
    
    
# WAP TO PROVE Polymorphism

class Vehicle:
    def __init__(self, brand, Move_type):
        self.engine = brand
        self.Move_type = Move_type
    def display(self):
        print(self.engine, self.Move_type)
    def move (self):
        print("Move")

class Car (Vehicle):
    pass

class Boat(Vehicle):
    def Move(self):
        print("Sail")

class Plane(Vehicle):
    def Move(self):
        print("Fly")

X = Plane("AirIndia","Boeing7")
X.display()
X.Move()


# WAP to prove Polymorphism in Appointments
class Appointment:
    def __init__(self, patient_name):
        self.patient_name = patient_name

    def schedule(self):
        print("Scheduling appointment")

class OPDAppointment(Appointment):
    def schedule(self):
        print("Scheduling OPD visit")

class EmergencyAppointment(Appointment):
    def schedule(self):
        print("Scheduling emergency care")

class TeleConsultation(Appointment):
    def schedule(self):
        print("Scheduling online consultation")


a1 = OPDAppointment("Ramesh")
a2 = EmergencyAppointment("Sita")
a3 = TeleConsultation("Arjun")

for appt in (a1, a2, a3):
    print(appt.patient_name)
    appt.schedule()
