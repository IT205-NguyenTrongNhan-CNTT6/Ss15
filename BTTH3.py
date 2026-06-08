available_seats = 50
flight_revenue = 0.0
BASE_PRICE = 2000.0


def calculate_ticket_price(quantity, ticket_class):
    """
    Tính tổng tiền vé.

    Args:
        quantity (int): Số lượng vé.
        ticket_class (int): 1 là Economy, 2 là Business.

    Returns:
        float: Tổng tiền sau khi cộng phí dịch vụ.
    """
    if ticket_class == 1:
        ticket_price = BASE_PRICE
    else:
        ticket_price = BASE_PRICE * 1.5
    subtotal = quantity * ticket_price
    service_fee = subtotal * 0.05
    total = subtotal + service_fee
    return subtotal, service_fee, total


def book_ticket(quantity, total_money):
    global available_seats
    global flight_revenue
    if quantity > available_seats:
        print(f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống.")
        return False
    available_seats -= quantity
    flight_revenue += total_money
    return True


def cancel_ticket(quantity):
    global available_seats
    global flight_revenue
    if available_seats + quantity > 50:
        print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
        return 0
    refund_money = quantity * BASE_PRICE * 0.8
    available_seats += quantity
    flight_revenue -= refund_money
    return refund_money


def print_report():
    """
    In báo cáo tình trạng chuyến bay.

    Returns:
        None
    """
    booked_seats = 50 - available_seats
    print("--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print("Sức chứa tối đa: 50")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue}")


def main():
    while True:
        print("""
============= SKYBOOKING SYSTEM =============
Chuyến bay: VN2026 | Khởi hành: Hà Nội
1. Đặt vé máy bay
2. Hủy vé & Hoàn tiền
3. Xem tình trạng chuyến bay
4. Đóng hệ thống
=============================================
""")

        choice = input("Chọn chức năng (1-4): ")

        match choice:
            case "1":
                print("--- ĐẶT VÉ MÁY BAY ---")

                try:
                    quantity = int(input("Nhập số lượng vé: "))
                    if quantity <= 0:
                        print("Số lượng vé không hợp lệ.")
                        continue
                    ticket_class = int(
                        input("Chọn hạng vé (1: Economy, 2: Business): ")
                    )
                    if ticket_class != 1 and ticket_class != 2:
                        print("Hạng vé không hợp lệ.")
                        continue
                    subtotal, service_fee, total = (
                        calculate_ticket_price(
                            quantity,
                            ticket_class
                        )
                    )
                    if book_ticket(quantity, total):
                        if ticket_class == 1:
                            class_name = "Economy"
                        else:
                            class_name = "Business"
                        print("-> Xác nhận đặt chỗ:")
                        print(
                            f"Số lượng: {quantity} | Hạng: {class_name}"
                        )
                        print(f"Tạm tính: ${subtotal}")
                        print(f"Phí dịch vụ (5%): ${service_fee}")
                        print(f"Tổng thanh toán: ${total}")
                        print(
                            f"Đặt vé thành công! Ghế trống còn lại: {available_seats}"
                        )
                except:
                    print("Vui lòng nhập đúng dữ liệu!")

            case "2":
                print("--- HỦY VÉ & HOÀN TIỀN ---")

                try:
                    quantity = int(
                        input("Nhập số lượng vé muốn hủy: ")
                    )
                    if quantity <= 0:
                        print("Số lượng vé không hợp lệ.")
                        continue
                    refund_money = cancel_ticket(quantity)
                    if refund_money > 0:
                        print(
                            f"Hủy vé thành công. Hệ thống đã hoàn lại: ${refund_money} (80% giá cơ bản)."
                        )
                        print(
                            f"Ghế trống hiện tại: {available_seats}"
                        )
                except:
                    print("Vui lòng nhập đúng dữ liệu!")
            case "3":
                print_report()
            case "4":
                print("Đóng hệ thống...")
                break
            case _:
                print("Lựa chọn không hợp lệ!")


main()