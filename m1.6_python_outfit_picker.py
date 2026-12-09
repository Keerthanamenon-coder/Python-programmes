temperature=int(input("Enter temp= "))
if  temperature<20:
     outfit= "jacket"
     print("It is cold and wear a ",outfit)
else:
     outfit="t shirt"
     print("It is warm and wear a ",outfit)

 #CHECKING RAIN
is_raining=input("Is it raining= (yes/no)")
if is_raining=="yes":
     print("Bring an umbrella")
windspeed=int(input("Enter the wind speed in km/hr= "))   
if windspeed>30:
     needs_windbreaker="yes"
     print(" It is windy today so wear a windbreaker over your ",outfit)
else:
     needs_windbreaker="no"
     print("It is calm today and you do not need a windbreaker ")

 #CHECKING PUDDLES
puddles=input("Are there puddles on the ground(yes/no)")
if puddles=="yes":
     shoetype="boots"
     print("The ground is wet wear ",shoetype)
else:
     shoetype="sneakers"
     print("The ground is clean wear ",shoetype)

     #WEATHER OUTFIT PICKER
print("Weather check is complete")
print("WEATHER OUTFIT PICKER: ")
print("Temperature is:",temperature)
print("Is it raining?",is_raining)
print ("Is a windbreaker needed:",needs_windbreaker)
print("What footwear is needed:",shoetype)

     

     


