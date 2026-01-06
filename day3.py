#dictionary
# Dictionary is a collection which is unordered, changeable and indexed. 
# In Python dictionaries are written with curly brackets, and they have keys and values.
# Dictionary Creation

a = {
    "name": "Sushant",
    "Age" : 29,
    "City": "Pune",
    "Leading Actor":True,
    "Movies": ["Khariyat", "Ms Dhoni", "Jersey"]
}

print(a)
print(type(a))
print("\n")


#Nested Dictionary
#Movie Database

Movie = {
    "Movie1" : {
        "name": "3 Idiots",
        "year": 2009,
        "actor": ["Aamir Khan", "R. Madhavan", "Sharman Joshi"]},
    "Movie2" : {
        "name": "MS Dhoni", 
        "year": 2016,
        "actor": ["Sushant Singh Rajput", "Kiara Advani", "Disha Patani"]},
    "Movie3" : {
        "name": "Jersey",
        "year": 2019,
        "actor": ["Nani", "Shraddha Srinath", "Ronit Kam"]}
}

print(Movie)
print("\n")


#Employee Database

Employee = {
    "Employee1":{
        "name":"Sham",
        "age":20,
        "salary":20000,
        "role":"Developer"},
    "Employee2":{
        "name":"Ram",
        "age":22,
        "salary":25000,
        "role":"Senior Developer"},
    "Employee3":{
        "name":"Rahul",
        "age":24,
        "salary":30000,
        "role":"Team Lead"
    }
    }
print(Employee)
print("\n")


#Shopping Cart
Shopping_Cart = {
    "Item1":{
        "name":"Laptop",
        "quantity":1,
        "price":50000},
    "Item2":{
        "name":"Smartphone",
        "quantity":2,
        "price":20000},
    "Item3":{
        "name":"Headphones",
        "quantity":1,
        "price":3000}
}
print(Shopping_Cart)
print("\n")

# Hospital Patient Records

Patient_list = {
    "patient1": {
        "name" : "ABC",
        "age" : 33,
        "Disease" : "Fever",
        "Opd": True},
    "patient2" :{
        "name" : "DEF",
        "age" : 45,
        "Disease" : "Diabetes",
        "Opd": False},
    "patient3" :{
        "name" : "XYZ",
        "age" : 29,
        "Disease" : "Asthma",
        "Opd": True
    }

    }
print(Patient_list)
print("\n")

#smart Home Appliances
Smart_Home = {
    "Appliance1":{
        "name":"Smart Light",
        "status":"On",
        "brightness":75},
    "Appliance2":{
        "name":"Smart Thermostat",
        "status":"Off",
        "temperature":22},
    "Appliance3":{
        "name":"Smart Lock",
        "status":"Locked",
        "battery_level":90}
}
print(Smart_Home)
print("\n")

