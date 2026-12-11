# simple_interest.py
print("25331A05P0 || Simple interest output")
print("===== SIMPLE INTEREST CALCULATOR =====")
name = input("Enter your name: ")
p = float(input("Enter the principal amount: "))
r = float(input("Enter the rate of interest (%): "))
t = float(input("Enter the time period (in years): "))

print("\nCalculation Details")
print("Name:", name)
print("Principal:", p)
print("Rate:", r, "%")
print("Time:", t, "years")

choice = input("\nDo you want to calculate? (yes/no): ")
if choice.lower() == "yes":
    si = (p * r * t) / 100
    total = p + si
    print("\n===== INTEREST REPORT =====")
    print("Principal Amount:", p)
    print("Simple Interest:", round(si, 2))
    print("Total Amount:", round(total, 2))
else:
    print("Calculation cancelled!")
