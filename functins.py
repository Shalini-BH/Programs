# Functions 
# 1.Patient Temperature Checker:
def fever(temp):
    if temp > 35:
        print("you are having a fever")
    else:
        print("you are having normal temperature")

temp = int(input("enter the temperature of the patient"))
fever(temp)
    
    
#2.BMI Calculator (Health Check)
def BMI_calc(h,w):
    bmif = w / (h * h)
    return bmif
print(BMI_calc(165,58))


## 3.Blood pressure calculator 
def blood_pressure(systolic, distolic):
    if systolic < 120 and distolic < 80:
        print("The blood pressure is normal")
    else:
        print("Consult Doctor")

A = int(input("enter the systolic "))
B = int(input("enter the Distolic "))
blood_pressure(A,B)


# 4.Appointment Slot Availability
def appointment(slots):
    if slots > 0:
        print("the Slots are available")
    else:
        print("slots are not available")
        
print(appointment(-2))



# 5.Oxygen Level Check (SpO₂)
def Oxy_level_check(A):
    if A >= 95:
        print("oxygen is normal")
    else:
        print("the oxygen need to be treated")

Oxy_level_check(105)



# 6.Patient Eligibility for Discharge
def discharge_allowed(days_admitted, stable):
 if days_admitted >= 3 and stable:
     return "Discharge approved."
 else:
     return "Continue treatment."
print(discharge_allowed(4, True))


# 7.Hospital Billing Amount
def hospital_bill(days, cost_per_day):
 return days * cost_per_day
print(hospital_bill(5, 2500))

