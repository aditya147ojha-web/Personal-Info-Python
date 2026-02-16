#Aditya personal info & age calculator
print("=" * 40)
p = "PERSONAL INFORMATION MANAGER "
print(p.upper())
print("=" * 40)
print("""
      
Please tell me about yourself: """)
print("-" * 40)
name = "Aditya "
age = 21 
city = "London"
hobby = "Reading"

#getting user's fav food

fav_food = input("what's your fav food? ")
while  fav_food == " ":
    print("Please enter valid food !")
    fav_food = input("what's your fav food? ")

#getting user's fav color
fav_color = input("what is your fav color ?")
while fav_color == " ":
    print("Please enter valid color !")
    fav_color = input("what is your fav color ?")
   
age_months= age*12

print("")
print("=" * 40)
u = "your information"
print(u.upper())
print("=" * 40)
print("")
print(f"Name: ", name.capitalize())      
print(f"Age: {age} years  ({age_months} months old)") 
print(f"City: ", city.capitalize()) 
print(f"Hobby: ", hobby.capitalize()) 
print("")
print(f"Fovarite Food:  {fav_food.upper()}") 
print(f"Favarite color:  {fav_color.upper()}")
print("")
print("=" * 40)
print("Thanks for using this program!")
print("=" * 40)