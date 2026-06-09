atm_vault_balance = 50000000
user_account_balance = 10000000


def display_balances():
    """
    Hiển thị số dư tài khoản và lượng tiền mặt còn trong ATM.

    Returns:
        None
    """
    print("\n--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND")


def deposit_money(amount):
    """
    Nạp tiền vào tài khoản và ATM.

    Args:
        amount (int): Số tiền muốn nạp.

    Returns:
        bool: True nếu thành công, False nếu thất bại.
    """
    global user_account_balance
    global atm_vault_balance

    if amount <= 0:
        return False

    user_account_balance += amount
    atm_vault_balance += amount

    return True


def check_withdrawal_rules(amount):
    """
    Kiểm tra các điều kiện rút tiền.

    Args:
        amount (int): Số tiền muốn rút.

    Returns:
        tuple:
            (status, total_deduction)
    """
    fee = 1100
    total_deduction = amount + fee

    if amount <= 0:
        return "INVALID_AMOUNT", 0

    if amount % 50000 != 0:
        return "INVALID_MULTIPLE", 0

    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS", total_deduction

    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH", total_deduction

    return "OK", total_deduction


def execute_withdrawal(total_deduction, amount_to_dispense):
    """
    Thực hiện giao dịch rút tiền.

    Args:
        total_deduction (int): Tổng tiền bị trừ.
        amount_to_dispense (int): Tiền ATM xuất ra.

    Returns:
        None
    """
    global user_account_balance
    global atm_vault_balance

    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense

    print("Giao dịch đang xử lý...")
    print("Phí giao dịch: 1,100 VND")
    print(f"Bạn đã rút thành công {amount_to_dispense:,} VND.")
    print(
        f"Số dư tài khoản còn lại: "
        f"{user_account_balance:,} VND."
    )


def main():
    """
    Hàm điều khiển chương trình ATM.

    Returns:
        None
    """
    while True:
        print("\n============= SMART ATM =============")
        print("1. Xem số dư")
        print("2. Nạp tiền")
        print("3. Rút tiền")
        print("4. Kết thúc giao dịch")
        print("=====================================")

        choice = input(
            "Vui lòng chọn giao dịch (1-4): "
        )

        if choice == "1":
            display_balances()

        elif choice == "2":
            print("\n--- NẠP TIỀN ---")

            try:
                amount = int(
                    input("Nhập số tiền muốn nạp: ")
                )

                if deposit_money(amount):
                    print(
                        f"Giao dịch thành công! "
                        f"Số dư tài khoản hiện tại: "
                        f"{user_account_balance:,} VND."
                    )
                else:
                    print("Số tiền không hợp lệ")

            except ValueError:
                print("Số tiền không hợp lệ")

        elif choice == "3":
            print("\n--- RÚT TIỀN ---")

            try:
                amount = int(
                    input("Nhập số tiền cần rút: ")
                )

                status, total_deduction = (
                    check_withdrawal_rules(amount)
                )

                if status == "INVALID_AMOUNT":
                    print("Số tiền không hợp lệ")

                elif status == "INVALID_MULTIPLE":
                    print(
                        "Số tiền rút phải là bội số của 50,000"
                    )

                elif status == "INSUFFICIENT_FUNDS":
                    print(
                        "Giao dịch thất bại: "
                        "Số dư tài khoản không đủ."
                    )

                elif status == "ATM_OUT_OF_CASH":
                    print(
                        "Giao dịch thất bại: "
                        "Máy ATM không đủ tiền mặt để phục vụ."
                    )

                elif status == "OK":
                    execute_withdrawal(
                        total_deduction,
                        amount
                    )

            except ValueError:
                print("Số tiền không hợp lệ")

        elif choice == "4":
            print(
                "Cảm ơn quý khách đã sử dụng dịch vụ!"
            )
            break

        else:
            print("Lựa chọn không hợp lệ.")


main()