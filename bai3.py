available_seats = 50
flight_revenue = 0.0
BASE_PRICE = 2000.0

menu = """
============= SKYBOOKING SYSTEM =============
Chuyến bay: VN2026 | Khởi hành: Hà Nội
1. Đặt vé máy bay
2. Hủy vé & Hoàn tiền
3. Xem tình trạng chuyến bay
4. Đóng hệ thống
=============================================
"""

def calculate_ticket_cost(quantity, ticket_class):
    # Theo yêu cầu: Hàm này tính toán và bắt buộc return tổng tiền
    if ticket_class == 1:
        price = BASE_PRICE
    else:
        price = BASE_PRICE * 1.5
        
    subtotal = price * quantity
    tax = subtotal * 0.05
    final_total = subtotal + tax
    
    return final_total

def process_booking(quantity, ticket_class, final_total):
    global available_seats, flight_revenue
    
    if quantity > available_seats:
        print(f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống.")
    else:
        available_seats -= quantity
        flight_revenue += final_total
        
        if ticket_class == 1:
            class_name = "Economy"
            subtotal = BASE_PRICE * quantity
        else:
            class_name = "Business"
            subtotal = (BASE_PRICE * 1.5) * quantity
        
        tax = subtotal * 0.05
        
        bill = f"""
    -> Xác nhận đặt chỗ:
    Số lượng: {quantity} | Hạng: {class_name}
    Tạm tính: ${subtotal}
    Phí dịch vụ (5%): ${tax}
    Tổng thanh toán: ${final_total}
    Đặt vé thành công! Ghế trống còn lại: {available_seats}
        """
        print(bill)

def process_refund(quantity):
    global available_seats, flight_revenue
    
    if available_seats + quantity > 50:
        print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
        return 0.0
    else:
        refund_amount = (BASE_PRICE * 0.8) * quantity
        available_seats += quantity
        flight_revenue -= refund_amount
        return refund_amount

def print_flight_status():
    """
    Hàm in ra tình trạng chuyến bay hiện tại.
    Hiển thị sức chứa, số ghế đã đặt, số ghế trống và tổng doanh thu.
    """
    global available_seats, flight_revenue
    booked_seats = 50 - available_seats
    print("--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: 50")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue}")

try:
    while True:
        print(menu)
        select = int(input("Chọn chức năng (1-4): "))

        if select == 1:
            print("--- ĐẶT VÉ MÁY BAY ---")
            
            while True:
                try:
                    quantity = int(input("Nhập số lượng vé: "))
                    if quantity <= 0:
                        print("Số lượng phải lớn hơn 0! Vui lòng nhập lại!")
                    else:
                        break
                except ValueError:
                    print("Cần nhập số! Vui lòng nhập lại!")
            
            while True:
                try:
                    ticket_class = int(input("Chọn hạng vé (1: Economy, 2: Business): "))
                    if ticket_class == 1 or ticket_class == 2:
                        break
                    else:
                        print("Vui lòng chọn đúng 1 hoặc 2!")
                except ValueError:
                    print("Cần nhập số! Vui lòng nhập lại!")
            
            final_total = calculate_ticket_cost(quantity, ticket_class)
            process_booking(quantity, ticket_class, final_total)

        elif select == 2:
            print("--- HỦY VÉ & HOÀN TIỀN ---")
            
            while True:
                try:
                    quantity = int(input("Nhập số lượng vé muốn hủy: "))
                    if quantity <= 0:
                        print("Số lượng phải lớn hơn 0! Vui lòng nhập lại!")
                    else:
                        break
                except ValueError:
                    print("Cần nhập số! Vui lòng nhập lại!")
            
            refunded = process_refund(quantity)
            if refunded > 0:
                print(f"Hủy vé thành công. Hệ thống đã hoàn lại: ${refunded} (80% giá cơ bản).")
                print(f"Ghế trống hiện tại: {available_seats}")

        elif select == 3:
            print_flight_status()

        elif select == 4:
            print("Đóng hệ thống thành công!!")
            break
        else:
            print("Vui lòng chọn đúng chức năng! Chức năng từ 1 - 4!!!")

except ValueError:
    print("Bạn cần nhập số để chọn Menu! Yêu cầu nhập lại!")