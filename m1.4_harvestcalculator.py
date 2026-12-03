field1=50
field2=80
field3=60
field4=90
field5=40
total=field1+field2+field3+field4+field5
average=total/5
print("total harvest",total)
print(" average per field: kg ",average)

#CALCULATING THE EARNINGS
perearning=15
totalearning=perearning*total
print("Total earning :",totalearning)

#BAGS PACKED AND LEFT OVER GRAIN
per_bag_weight=25
number_of_bags=total//per_bag_weight
print("The number of bags are:",number_of_bags)
left_over= total % per_bag_weight
print("The amount left over:",left_over)

#COMPARING HARVESTS
previous_harvest=500
print ("is it better than last year? ",total > previous_harvest)
print ("is it same as last year? ",total == previous_harvest)
print ("is it at least as good as last year? ",total <= previous_harvest)
field6=30
total += field6
fields_reduced=15
total-=fields_reduced
final_bag_count=total//per_bag_weight
print("The final bag count: ",final_bag_count)


