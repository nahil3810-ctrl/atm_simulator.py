pin = "1234"
balance = 1000
opening_balance = 1000
max_attempts = 3
deposit_limit = 10000
withdrawal_limit = 2000
withdrawn_in_session = 0
denominations = [200, 100, 50]
history = []  # [tx_number, tx_type, amount, balance_after]
next_tx_number = 1
print("Welcome to the ATM Simulator.")

logged_in = False
attempts_used = 0

while attempts_used < max_attempts and not logged_in:
    entered_pin = input("Enter PIN: ")
    attempts_used += 1

    is_four_digits = True
    if len(entered_pin) != 4:
        is_four_digits = False
    else:
        for ch in entered_pin:
            if ch < "0" or ch > "9":
                is_four_digits = False

    if is_four_digits and entered_pin == pin:
        logged_in = True
        print("Login successful.")
    else:
        remaining_attempts = max_attempts - attempts_used
        if remaining_attempts > 0:
            print("Invalid PIN. Remaining attempts: " + str(remaining_attempts))

if not logged_in:
    print("Access denied. Too many incorrect attempts.")
else:
    running = True
    while running:
        print("\n========== ATM MAIN MENU ==========")
        print("1. Check balance")
        print("2. Deposit cash")
        print("5. Transaction history")
        print("6. Filter transactions")
        print("3. Withdraw cash")
        print("7. Session summary")
        print("4. Change PIN")
        print("8. Exit")
        choice = input("Select an option (1-8): ")

        valid_choices = ["1", "2", "3", "4", "5", "6", "7", "8"]
        is_valid_choice = False
        for c in valid_choices:
            if choice == c:
                is_valid_choice = True
          
        if not is_valid_choice:
            print("Error: invalid menu choice.")
        elif choice == "1":
            print("Current balance: EGP " + str(balance))   
        elif choice == "2":
            raw_amount = input("Enter deposit amount (EGP): ")
            valid_num = True
            if len(raw_amount) < 1 or len(raw_amount) > 5:
                valid_num = False
            else:
                for ch in raw_amount:
                    if ch < "0" or ch > "9":
                        valid_num = False

            if not valid_num:
                print("Error: enter a valid whole number between 1 and 10000.")
            else:
                amount = int(raw_amount)
                if amount < 1 or amount > deposit_limit:
                    print("Error: deposit amount must be between EGP 1 and EGP 10000.")
                else:
                    print("Proposed deposit: EGP " + str(amount))
                    confirm = ""
                    while confirm != "Y" and confirm != "y" and confirm != "N" and confirm != "n":
                        confirm = input("Confirm (Y/N): ")
                        if confirm != "Y" and confirm != "y" and confirm != "N" and confirm != "n":
                            print("Please enter Y or N.")

                    if confirm == "N" or confirm == "n":
                        print("Deposit cancelled.")
                    else:
                        balance += amount
                        history.append([next_tx_number, "Deposit", amount, balance])
                        next_tx_number += 1
                        print("Deposit successful. Balance: EGP " + str(balance))
        elif choice == "3":
            raw_amount = input("Enter withdrawal amount (EGP): ")
            valid_num = True
            if len(raw_amount) < 1 or len(raw_amount) > 5:
                valid_num = False
            else:
                for ch in raw_amount:
                    if ch < "0" or ch > "9":
                        valid_num = False

            if not valid_num:
                print("Error: enter a valid positive whole amount.")
            else:
                amount = int(raw_amount)
                remaining_allowance = withdrawal_limit - withdrawn_in_session

                if amount <= 0 or amount % 50 != 0:
                    print("Error: amount must be a positive multiple of EGP 50.")
                elif amount > balance:
                    print("Error: insufficient balance.")
                elif amount > remaining_allowance:
                    print("Error: exceeds remaining session withdrawal allowance (EGP " + str(remaining_allowance) + ").")
                else:
                    print("Proposed withdrawal: EGP " + str(amount))
                    confirm = ""
                    while confirm != "Y" and confirm != "y" and confirm != "N" and confirm != "n":
                        confirm = input("Confirm (Y/N): ")
                        if confirm != "Y" and confirm != "y" and confirm != "N" and confirm != "n":
                            print("Please enter Y or N.")

                    if confirm == "N" or confirm == "n":
                        print("Withdrawal cancelled.")
                    else:
                        balance -= amount
                        withdrawn_in_session += amount
                        history.append([next_tx_number, "Withdrawal", amount, balance])
                        next_tx_number += 1

                        remaining_cash = amount
                        breakdown_parts = []
                        for note in denominations:
                            count_notes = remaining_cash // note
                            remaining_cash = remaining_cash % note
                            breakdown_parts.append(str(note) + "x" + str(count_notes))

                        breakdown_text = ", ".join(breakdown_parts)
                        remaining_allowance = withdrawal_limit - withdrawn_in_session
                        print("Withdrawal successful.")
                        print("Cash: " + breakdown_text + " | Balance: EGP " + str(balance))
                        print("Remaining withdrawal allowance: EGP " + str(remaining_allowance ))
        elif choice == "4":
            current_pin = input("Enter current PIN: ")
            if current_pin != pin:
                print("Error: incorrect current PIN.")
            else:
                new_pin_1 = input("Enter new 4-digit PIN: ")
                new_pin_2 = input("Re-enter new 4-digit PIN: ")

                valid_new_pin = True
                if len(new_pin_1) != 4:
                    valid_new_pin = False
                else:
                    for ch in new_pin_1:
                        if ch < "0" or ch > "9":
                            valid_new_pin = False

                if not valid_new_pin:
                    print("Error: PIN must contain exactly 4 digits.")
                elif new_pin_1 != new_pin_2:
                    print("Error: PIN entries do not match.")
                elif new_pin_1 == pin:
                    print("Error: new PIN must be different from current PIN.")
                else:
                    pin = new_pin_1
                    print("PIN updated successfully.")   
        elif choice == "5":
            if len(history) == 0:
                print("No transactions recorded in this session.")
            else:
                print("\n--- Transaction History ---")
                for tx in history:
                    tx_num = tx[0]
                    tx_type = tx[1]
                    tx_amount = tx[2]
                    tx_balance = tx[3]
                    print(str(tx_num) + ". " + tx_type + " | EGP " + str(tx_amount) + " | Balance: EGP " + str(tx_balance))

        elif choice == "6":
            print("Filter by type:")
            print("1. Deposit")
            print("2. Withdrawal")
            filter_choice = input("Select filter (1-2): ")

            if filter_choice != "1" and filter_choice != "2":
                print("Error: invalid filter choice.")
            else:
                target_type = "Deposit"
                if filter_choice == "2":
                    target_type = "Withdrawal"

                matched_count = 0
                print("\n--- Filtered Transactions (" + target_type + ") ---")
                for tx in history:
                    if tx[1] == target_type:
                        matched_count += 1
                        print(str(tx[0]) + ". " + tx[1] + " | EGP " + str(tx[2]) + " | Balance: EGP " + str(tx[3]))

                if matched_count == 0:
                    print("No " + target_type + " transactions found.")
        elif choice == "7":
            deposit_count = 0
            deposit_total = 0
            withdrawal_count = 0
            withdrawal_total = 0

            for tx in history:
                if tx[1] == "Deposit":
                    deposit_count += 1
                    deposit_total += tx[2]
                elif tx[1] == "Withdrawal":
                    withdrawal_count += 1
                    withdrawal_total += tx[2]

            remaining_allowance = withdrawal_limit - withdrawn_in_session

            print("\n========== SESSION SUMMARY ==========")
            print("Total transactions: " + str(len(history)))
            print("Deposits: " + str(deposit_count) + " | Total deposited: EGP " + str(deposit_total))
            print("Withdrawals: " + str(withdrawal_count) + " | Total withdrawn: EGP " + str(withdrawal_total))
            print("Remaining withdrawal allowance: EGP " + str(remaining_allowance))
            print("Current balance: EGP " + str(balance))

        elif choice == "8":
            print("Thank you for using the ATM. Goodbye.")
            running = False