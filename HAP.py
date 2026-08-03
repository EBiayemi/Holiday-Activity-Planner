print("Holiday Activity Planner")
print("------------------------")
choice = int(input("Choose 1 for Beach Holiday or 2 for Mountatin Holiday: "))
if choice == 1:
    activity = int(input("Choose 1 for swimming or 2 for Sandcastle Building: "))
    if activity == 1:
        print("Swimming: Enjoy a fun day swimming at the beach!")
    else:
        print("Sandcastle Building: Build a cool sandcastle on the beach!")
elif choice == 2:
    activity = int(input("Choose 1 for hiking or 2 for camping: "))
    if activity == 1:
        print("Hiking: Explore the mountain trails!")
    else:
        print("camping: Set up a tent and enjoy the outdoors!")
else:
    print("Invalid choice")