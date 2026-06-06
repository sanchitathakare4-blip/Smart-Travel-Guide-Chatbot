print("=" * 60)
print("🌍 SMART TRAVEL GUIDE CHATBOT 🌍")
print("=" * 60)

name = input("Enter Your Name: ")

print(f"\nWelcome {name}! ✈️")
print("I am your Smart Travel Assistant.")
print("Let's plan your next trip!\n")

while True:

    print("\n" + "=" * 60)
    print("1. Hill Stations")
    print("2. Beaches")
    print("3. Family Trips")
    print("4. Solo Travel")
    print("5. Budget Planner")
    print("6. Travel Cost Estimator")
    print("7. Packing Checklist")
    print("8. Safety Tips")
    print("9. Exit")
    print("=" * 60)

    choice = input("Choose an option: ")

    if choice == "1":

        print("\n🏔 Top Hill Stations")
        print("• Manali")
        print("• Shimla")
        print("• Munnar")
        print("• Darjeeling")

    elif choice == "2":

        print("\n🏖 Top Beach Destinations")
        print("• Goa")
        print("• Gokarna")
        print("• Kovalam")
        print("• Andaman Islands")

    elif choice == "3":

        print("\n👨‍👩‍👧 Family Trip Destinations")
        print("• Jaipur")
        print("• Kerala")
        print("• Udaipur")
        print("• Ooty")

    elif choice == "4":

        print("\n🎒 Solo Travel Destinations")
        print("• Rishikesh")
        print("• Hampi")
        print("• Pondicherry")
        print("• McLeod Ganj")

    elif choice == "5":

        budget = int(input("Enter your budget (₹): "))

        if budget < 5000:
            print("💡 Recommendation: Local sightseeing and short trips.")

        elif budget < 15000:
            print("💡 Recommendation: Goa, Jaipur, Hampi.")

        elif budget < 30000:
            print("💡 Recommendation: Manali, Shimla, Kerala.")

        else:
            print("💡 Recommendation: Kashmir, Andaman, North-East India.")

    elif choice == "6":

        days = int(input("How many days is your trip? "))

        daily_budget = int(input("Daily Budget (₹): "))

        total = days * daily_budget

        print(f"\n💰 Estimated Trip Cost = ₹{total}")

    elif choice == "7":

        print("\n🎒 Packing Checklist")
        print("✓ Clothes")
        print("✓ Charger")
        print("✓ Power Bank")
        print("✓ Medicines")
        print("✓ ID Proof")
        print("✓ Water Bottle")
        print("✓ Cash / ATM Card")

    elif choice == "8":

        print("\n🛡 Travel Safety Tips")
        print("✓ Keep emergency contacts saved")
        print("✓ Carry identity proof")
        print("✓ Avoid isolated places at night")
        print("✓ Keep valuables secure")
        print("✓ Share live location with family")

    elif choice == "9":

        print(f"\nThank You {name}! ❤️")
        print("Have a Safe Journey ✈️")
        break

    else:

        print("\n❌ Invalid Choice! Try Again.")