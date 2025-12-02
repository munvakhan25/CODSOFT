import time
print("\n🌟 Welcome to Smart Calculator 🌟")
time.sleep(0.6)
while True:
    print("\n---------------------------------")
    print("Choose an operation:")
    print("➕ 1. Addition")
    print("➖ 2. Subtraction")
    print("✖  3. Multiplication")
    print("➗ 4. Division")
    print("❌ 5. Exit")
    print("---------------------------------")
    choice = input("Enter your choice (1-5): ")
    if choice == "5":
        print("\n👋 Thanks for using Smart Calculator!")
        break
    if choice not in ["1", "2", "3", "4"]:
        print("\n⚠ Invalid option, please try again.")
        continue
    try:
        num1 = float(input("\nEnter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("\n⚠ Please enter valid numbers only.")
        continue
    print("\n⏳ Calculating...")
    time.sleep(0.8)
    if choice == "1":
        result = num1 + num2
        print(f"\nResult: {num1} + {num2} = {result} ✔")
    elif choice == "2":
        result = num1 - num2
        print(f"\nResult: {num1} - {num2} = {result} ✔")
    elif choice == "3":
        result = num1 * num2
        print(f"\nResult: {num1} × {num2} = {result} ✔")
    elif choice == "4":
        if num2 == 0:
            print("\n🚫 Error: Division by zero is not allowed.")
        else:
            result = num1 / num2
            print(f"\nResult: {num1} ÷ {num2} = {result} ✔")
    again = input("\n🔁 Do you want to calculate again? (y/n): ").lower()
    if again != "y":
        print("\n👋 Closing calculator... Have a great day!")
        break