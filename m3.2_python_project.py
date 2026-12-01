member_name=input("What is your name" )
club_name=input("club name:")
member_number=8
points=9.5
is_active=True
print("Name",type(member_name))
print("Club Name",type(club_name))
print("Member Number",type(member_number))
print("Points are",type(points))
print("Active Member",type(is_active))
str(member_number)
badge_code=member_name[0:3]+club_name[-1]+str(member_number)
str(badge_code)
str(points)
print("Club Badge:")
print("Member:"+member_name)
print("Club:"+club_name)
print("Code:", badge_code)
print("Points:"+str(points)+"|Is active?"+str(is_active))




