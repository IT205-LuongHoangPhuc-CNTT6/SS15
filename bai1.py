inventory_stock = 100
total_revenue = 0.0

menu = """
============= TECHSTORE MANAGEMENT SYSTEM ==========
1. Nhập thêm hàng vào kho 
2. Bán hàng (Tính toán hóa đơn)
3. Xem báo cáo tổng quan 
4. Thoát chương trình 
====================================================
"""

def add_stock(amount):
    global inventory_stock
    print(f"Đã nhập thành công {amount} sản phẩm.")
    inventory_stock += amount 

def process_sale(quantity):
    global inventory_stock
    if quantity > inventory_stock:
        print(f"Lỗi : Không đủ hàng trong kho. Tồn kho còn lại chỉ còn {inventory_stock}")
    else:
        return 0 
def calculate_final_price(quantity, price):
    global inventory_stock, total_revenue
    total_temp = quantity * price 
    if total_temp >= 1000:
        discount = total_temp * 0.1 
        vat = (total_temp - discount) * 0.08 
    final_total = total_temp - discount + vat 
    inventory_stock -= quantity
    total_revenue += final_total
    bill = f"""
-> Hóa đơn chi tiết:
Số lượng: {quantity} | Đơn giá: ${price}
Tạm tính: ${total_temp}
Giảm giá (10%): ${discount}
Thuế VAT (8%): &{vat}
Tổng thanh toán: ${final_total}
Đã bán Thành công!!!
    """
    print(bill)

def print_report():
    #In ra số lượng còn lại trong kho 
    #In ra tổng doanh thu bán được 
    global inventory_stock, total_revenue
    print("----- Báo cáo kinh doanh -----")
    print(f"Số hàng còn tồn trong kho là: {inventory_stock}")
    print(f"Tổng doanh thu: {total_revenue}")


try:
    while True:
        print(menu)
        select = int(input("Chọn chức năng (1-4): "))

        if select == 1:
            print("----- Nhập hàng ------")
            amount = int(input("Nhập số lượng sản phẩm muốn thêm: "))
            add_stock(amount)
            print(f"Tồn kho hiện tại: {inventory_stock}")
        elif select == 2:
            print("--- Bán hàng ---")
            while True:
                try:
                    quantity = int(input("Nhập số lượng muốn mua: "))
                    if quantity <= 0:
                       print("Không được nhập số âm! Vui lòng nhập lại!")
                    else:
                       break 
                except ValueError:
                    print("Cần nhập số! Vui lòng nhập lại!")
            
            while True:
                try:
                    price = int(input("Nhập vào đơn giá sản phẩm: "))
                    if price <= 0:
                       print("Không được nhập số âm! Vui lòng nhập lại!")
                    else:
                       break 
                except ValueError:
                    print("Cần nhập số! Vui lòng nhập lại!")
            if process_sale(quantity) == 0:
                calculate_final_price(quantity, price)

        elif select == 3:
            print_report()
        elif select == 4:
            print("Thoát chương trình thành công!!")
            break
        else:
            print("Vui lòng cọn đúng chức năng! Chức năng từ 1 - 4!!!")
except ValueError:
    print("Bạn cần nhập số! Yêu cầu nhập lại!")
    