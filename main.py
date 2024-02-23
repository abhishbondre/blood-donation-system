def authenticate(password):
    admin_password = "admin123"
    return password == admin_password


def add_donor(donor_db):
    name = input("Enter donor's name: ")
    blood_type = input("Enter donor's blood type: ")
    amount_donated = float(input("Enter the amount of blood donated (in ml): "))

    donor_id = len(donor_db) + 1

    donor_info = {
        'Donor ID': donor_id,
        'Name': name,
        'Blood Type': blood_type,
        'Amount Donated (ml)': amount_donated
    }
    donor_db.append(donor_info)
    print("Donor added successfully.")


def add_recipient(recipient_db, donor_db):
    name = input("Enter recipient's name: ")
    blood_type = input("Enter recipient's blood type: ")
    amount_needed = float(input("Enter the amount of blood needed (in ml): "))

    recipient_info = {
        'Name': name,
        'Blood Type': blood_type,
        'Amount Needed (ml)': amount_needed
    }
    recipient_db.append(recipient_info)
    print("Recipient added successfully.")

    # Subtract blood from donor database
    for donor in donor_db:
        if donor['Blood Type'] == blood_type:
            if donor['Amount Donated (ml)'] >= amount_needed:
                donor['Amount Donated (ml)'] -= amount_needed
                break
            else:
                print("Insufficient stock for the required blood type.")
                break
    else:
        print("No donors found for the required blood type.")


def check_available_stocks(donor_db):
    print("Available stocks:")
    blood_types = set(donor['Blood Type'] for donor in donor_db)
    for blood_type in blood_types:
        total_stock = sum(
            donor['Amount Donated (ml)']
            for donor in donor_db
            if donor['Blood Type'] == blood_type
        )
        print(f"{blood_type}: {total_stock} ml")


def match_donor(recipient_blood_type, donor_db):
    available_donors = [
        donor for donor in donor_db
        if donor['Blood Type'] == recipient_blood_type
    ]
    if available_donors:
        print("Available donors for the required blood type:")
        for donor in available_donors:
            print(
                f"Donor ID: {donor['Donor ID']}, "
                f"Name: {donor['Name']}, "
                f"Blood Type: {donor['Blood Type']}"
            )
    else:
        print("No available donors for the required blood type.")


def display_menu():
    print("\nMenu:")
    print("1. Add Donor")
    print("2. Add Recipient")
    print("3. Check Available Stocks")
    print("4. Match Donor")
    print("5. Exit")


def main():
    donor_db = []
    recipient_db = []

    while True:
        password = input("Enter the password to access the program: ")
        if authenticate(password):
            break
        else:
            print("Incorrect password. Try again.")

    while True:
        display_menu()
        choice = input("Enter your choice: ")

        if choice == '1':
            add_donor(donor_db)
        elif choice == '2':
            add_recipient(recipient_db, donor_db)
        elif choice == '3':
            check_available_stocks(donor_db)
        elif choice == '4':
            blood_type = input("Enter the blood type required: ")
            match_donor(blood_type, donor_db)
        elif choice == '5':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please enter a valid option.")


if __name__ == "__main__":
    main()
