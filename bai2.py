atm_vault_balance = 5000000
user_account_balance = 10000000 

menu = """
========== SMART ATM =========
1. Xem số dư 
2. Nạp tiền 
3. Rút tiền 
4. Kết thúc giao dịch 
==============================
"""

def display_balances():
    print(f"Tài khoản cảu bạn: {user_account_balance} VND")
    print(f"Tiền mặt trong ATM: {atm_vault_balance} VND")

def deposit_money(amount):
    global user_account_balance, atm_vault_balance
    user_account_balance += amount
    atm_vault_balance += amount 
    return True
    print("=== Thông Báo ===")
    print("Giao dịch thành công!")
    print(f"Số dư hiện tại của quý khách là {user_account_balance}") 


def check_withdrawal_rules(amount):
    global user_account_balance, atm_vault_balance
    fee = 100
    total_deduction = amount + fee 
    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS"
    elif amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"
    else:
        return "OK"
    
def execute_withdrawal(total_deduction, amount_to_dispense):
    global user_account_balance, atm_vault_balance
    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense
    fee = total_deduction - amount_to_dispense

    print("Giao dịch đang xử lý...")
    print(f"Phí giao dịch: {fee:,} VND")
    print(f"Bạn đã rút thành công {amount_to_dispense:,} VND.")
    print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND.")

try:
    while True:
        print(menu)
        select = int(input("Vui lòng chọn giao dich (1-4): "))

        if select == 1:
            print("--- Số dư Tài khoản ---")
            display_balances()
        elif select == 2:
            print("--- Nạp Tiền ---")
            while True:
                try:
                    amount = int(input("Nhập vào số tiền muốn nạp: "))
                    if amount <= 0 :
                        print("Không hợp lệ! Vui lòng nhập lại")
                    else:
                        break
                except ValueError:
                    print("Vui lòng nhập vào số hợp lệ!")

            if deposit_money(amount) == True:
                print(f"Giao dịch thành công! Số dư hiện tại của bạn là {user_account_balance}")      
        
        elif select == 3:
            print("--- Rút Tiền ---")
            while True:
                try:
                    amount = int(input("Nhập vào số tiền muốn rút: "))
                    if amount <= 0 :
                        print("Không hợp lệ! Vui lòng nhập lại")
                    else:
                        break
                except ValueError:
                    print("Vui lòng nhập vào số hợp lệ!")

            status = check_withdrawal_rules(amount)
            if status == "INSUFFICIENT_FUNDS":
                print("Giao dịch thất bại: Số dư tài khoản không đủ để thực hiện (bao gồm cả phí).")
            elif status == "ATM_OUT_OF_CASH":
                print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
            elif status == "OK":
                fee = 1100
                total_deduction = amount + fee
                execute_withdrawal(total_deduction, amount)
        elif select == 4:
            print("Cảm ơn quý khách đã sử dụng dịch vụ!")
            break
except ValueError:
    print("Bạn cần nhập số! Yêu cầu nhập lại!")
