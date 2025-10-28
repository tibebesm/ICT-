# Created on iPad.
hour = int(input("Enter the hour (1–24): "))
if 5 <= hour <= 11:
    print("Morning")
elif 12 <= hour <= 16:
    print("Afternoon")
elif 17 <= hour <= 20:
    print("Evening")
elif 1 <= hour <= 4 or hour == 24:
    print("Night")
else:
    print("Invalid hour")