print("===  Holiday Activity Planner ===")
region=int(input(" 1: Beach , 2: Mountain"))
if region==1:
    beach_activity=int(input("1: Beach games with a swim, 2: Surf board with lunch "))
    if beach_activity==1:
        print("You have picked Beach games, this will include volley ball and a deep swim.")
    else:
        print("You have picked Surf boarding, this will include a free surf board with a tasty lunch.")

elif region==2:
    mountain_activity=int(input("1: Mountain biking, 2: Deep Mountain hike "))
    if mountain_activity==1:
        print("You have picked Mountain biking, that will include a free mountain bike with a waterbottle.")   
    else:    
        print("You have picked deep mountain hike, that will include a big bagpack and a free trip to the top of the Mountain.")

print("=== Your Activity for this Holiday is Planned! ===")        