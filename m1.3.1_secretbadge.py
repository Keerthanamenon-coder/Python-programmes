name=input ("what is your name? ")

gadget=input (" what is your favourite gadget ")
agentNumber =9
speedRating =5.5
missionCount=8
height =3.3
activelyworking =True
print ("Name ",type(name))
print("Gadget ",type(gadget))
print("speed rating ",type(speedRating))

code=name[0:3]+name[-1]
reversed_gadget=gadget[::-1]
print ("Secret code name:",code)
print ("Reversed gadget",reversed_gadget)

#creating badge lines
badge_line1="AGENT "+ code
badge_line2="ID "+str(agentNumber)+" | "+" MISSION COUNT " +str(missionCount)
badge_line3=" SPEED "+str(speedRating)+" | "+" ACTIVE " +str(activelyworking)
badge_line4=" SECRET GADGET CODE "+reversed_gadget

#Printing secret agent badge
print(" \SECRET AGENT BADGE \n ")
print (badge_line1)
print (badge_line2)
print(badge_line3)
print(badge_line4)




