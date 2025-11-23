import datetime

print(" SMART FERTILIZER REMINDER SYSTEM ")

print("\n1. Wheat")
print("2. Rice")
print("3. Sugarcane")

choice = int(input("\nEnter your choice (1-3): "))
today = datetime.date.today()

if choice == 1:
    print("\nYou selected: WHEAT")
    print("\nFertilizer Schedule:")
    print("Day 0  : Apply Urea – 30 kg per acre")
    print("Day 21 : Apply NPK – 20 kg per acre")
    print("Day 45 : Apply Potash – 10 kg per acre")

    print("\nReminder Dates:")
    print("Urea       :", today)
    print("NPK        :", today + datetime.timedelta(days=21))
    print("Potash     :", today + datetime.timedelta(days=45))

elif choice == 2:
    print("\n You selected: RICE")
    print("\nFertilizer Schedule:")
    print("Day 0  : Apply DAP – 30 kg per acre")
    print("Day 20 : Apply Urea – 20 kg per acre")
    print("Day 40 : Apply Zinc – 10 kg per acre")

    print("\n Reminder Dates:")
    print("DAP        :", today)
    print("Urea       :", today + datetime.timedelta(days=20))
    print("Zinc       :", today + datetime.timedelta(days=40))

elif choice == 3:
    print("\nYou selected: SUGARCANE")
    print("\nFertilizer Schedule:")
    print("Day 0  : Apply Compost – 30 kg")
    print("Day 30 : Apply NPK – 25 kg")
    print("Day 60 : Apply Urea – 20 kg")

    print("\n Reminder Dates:")
    print("Compost    :", today)
    print("NPK        :", today + datetime.timedelta(days=30))
    print("Urea       :", today + datetime.timedelta(days=60))

else:
    print("\nInvalid choice. Please select 1, 2, or 3.")

print("\n Reminder setup completed!")