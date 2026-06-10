import logging

logging.basicConfig(
    filename="arena_tickets.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

ticket_db = [
    {"ticket_id": "T01", "buyer_name": "Nguyen Van A", "price": 500.0, "status": "Booked", "seat": ("A", 1)},
    {"ticket_id": "T02", "buyer_name": "Tran Thi B", "price": 300.0, "status": "Cancelled", "seat": ("B", 5)},
    {"ticket_id": "T03", "buyer_name": "Le Van C", "price": 500.0, "status": "Booked", "seat": ("A", 2)}
]

# Chức năng 1: Xem danh sách vé đã bán
def display_tickets(tickets):
    if len(tickets) == 0:
        print("Hiện chưa có vé nào trong hệ thống.")
        return
        
    print("\n--- DANH SÁCH VÉ ---")
    print(f"{'Mã Vé':<5} | {'Tên Khách Hàng':<15} | {'Giá Vé':<7} | {'Chỗ Ngồi':<8} | Trạng Thái")
    print("-" * 59)

    for i in tickets:
        try:
            seat_new = f"{i['seat'][0]}-{i['seat'][1]}"
            status = i["status"]
            if status == "Cancelled":
                status += " [ĐÃ HỦY]"
            print(f"{i['ticket_id']:<5} | {i['buyer_name']:<15} | {i['price']:<7} | {seat_new:<8} | {status}")
        except KeyError as e:
            print("Lỗi: Một vé đang bị thiếu dữ liệu, vui lòng kiểm tra lại.")
            # Format đúng chữ ERROR theo log mẫu của đề bài
            logging.error(f"Missing key while displaying ticket: {e}")
            print("-" * 59)
            return
            
    print("-" * 59)
    logging.info("User viewed ticket list.")

# Chức năng 2: Đặt vé mới
def book_tickets(tickets):
    print("\n--- ĐẶT VÉ MỚI ---")
    new_id = input("Nhập mã vé: ").strip().upper()
    
    is_flag = 0
    for i in tickets:
        if i["ticket_id"] == new_id:
            is_flag = 1
            break
            
    if is_flag == 1:
        print(f"Lỗi: Mã vé {new_id} đã tồn tại.")
        logging.warning(f"Duplicate ticket ID entered: {new_id}")
        return
        
    new_name = input("Nhập tên khách hàng: ").strip()
    
    # Vòng lặp ép giá vé hợp lệ
    while True:
        try:
            new_price_str = input("Nhập giá vé: ").strip()
            new_price = float(new_price_str)
            if new_price > 0:
                break
            print("Giá vé phải lớn hơn 0. Vui lòng nhập lại.")
        except ValueError:
            print("Giá vé phải là số. Vui lòng nhập lại.")
            logging.warning("Invalid price input while booking ticket")

    new_area = input("Nhập khu vực ghế: ").strip().upper()

    # Vòng lặp ép số ghế hợp lệ
    while True:
        try:
            new_seat_num_str = input("Nhập số ghế: ").strip()
            new_seat_num = int(new_seat_num_str)
            break
        except ValueError:
            print("Số ghế phải là số nguyên. Vui lòng nhập lại.")

    # Gói thông tin và thêm vào mảng lớn
    new_ticket = {
        "ticket_id": new_id,
        "buyer_name": new_name,
        "price": new_price,
        "status": "Booked",
        "seat": (new_area, new_seat_num)
    }
    tickets.append(new_ticket)
    print(f"Thành công: Đã đặt vé {new_id} cho khách hàng {new_name}.")
    logging.info(f"Booked new ticket {new_id} for {new_name}")

# Chức năng 3: Đổi chỗ ngồi
def change_seat(tickets):
    print("\n--- ĐỔI CHỖ NGỒI ---")
    search_id = input("Nhập mã vé cần đổi chỗ: ").strip().upper()
    
    flag_ticket = None
    for i in tickets:
        if i["ticket_id"] == search_id:
            flag_ticket = i
            break
            
    if flag_ticket is None:
        print(f"Không tìm thấy vé mang mã {search_id}.")
        logging.warning(f"Change seat failed - Ticket {search_id} not found")
        return

    new_row = input("Nhập khu vực ghế mới: ").strip().upper()
    
    while True:
        try:
            new_num_str = input("Nhập số ghế mới: ").strip()
            new_num = int(new_num_str)
            break
        except ValueError:
            print("Số ghế phải là số nguyên. Vui lòng nhập lại.")

    # Ghi đè bằng một Tuple mới hoàn toàn để vượt qua tính bất biến
    flag_ticket["seat"] = (new_row, new_num)
    print(f"Thành công: Đã đổi chỗ vé {search_id} sang {new_row}-{new_num}.")
    logging.info(f"Seat changed for ticket {search_id} to {new_row}-{new_num}")

# Chức năng 4: Hủy vé
def cancel_ticket(tickets):
    print("\n--- HỦY VÉ ---")
    search_id = input("Nhập mã vé cần hủy: ").strip().upper()
    
    flag_ticket = None
    for i in tickets:
        if i["ticket_id"] == search_id:
            flag_ticket = i
            break
            
    if flag_ticket is None:
        print(f"Không tìm thấy vé mang mã {search_id}.")
        logging.warning(f"Cancel ticket failed - Ticket {search_id} not found")
        return

    if flag_ticket["status"] == "Cancelled":
        print(f"Vé {search_id} đã ở trạng thái Cancelled trước đó.")
    else:
        flag_ticket["status"] = "Cancelled"
        print(f"Thành công: Vé {search_id} đã được hủy.")
        logging.warning(f"Ticket {search_id} has been cancelled.")

# Hàm phụ trợ tính doanh thu độc lập 
def calculate_total_revenue(ticket_list):
    total = 0.0
    for i in ticket_list:
        # Debugging lỗi logic: Chỉ cộng dồn những vé có trạng thái Booked
        if i["status"] == "Booked":
            total += i["price"]
    return total

# Chức năng 5: Báo cáo doanh thu 
def calculate_revenue(tickets):
    print("\n--- BÁO CÁO DOANH THU ---")
    booked_count = 0
    cancelled_count = 0
    
    for i in tickets:
        try:
            if i["status"] == "Booked":
                booked_count += 1
            elif i["status"] == "Cancelled":
                cancelled_count += 1
        except KeyError as e:
            print("Lỗi: Một vé đang bị thiếu dữ liệu doanh thu.")
            print("Tổng doanh thu hợp lệ: 0.0")
            logging.error(f"Missing key while calculating revenue: {e}")
            return

    # Gọi hàm phụ trợ tính tổng doanh thu
    total_rev = calculate_total_revenue(tickets)
    
    print(f"Tổng số vé đã đặt: {booked_count}")
    print(f"Tổng số vé đã hủy: {cancelled_count}")
    print(f"Tổng doanh thu hợp lệ: {total_rev:,}")
    logging.info(f"Revenue report generated. Total: {total_rev}")

# Vòng lặp điều hướng chính
if __name__ == "__main__":
    while True:
        print("""
        === HỆ THỐNG QUẢN LÝ VÉ RIKKEI ESPORTS ===
        1. Xem danh sách vé đã bán
        2. Đặt vé mới
        3. Đổi chỗ ngồi (Cập nhật vé)
        4. Hủy vé
        5. Báo cáo doanh thu
        6. Thoát chương trình
        ======================================== 
        """)

        choice_str = input("Chọn chức năng (1-6): ").strip()
        if not choice_str.isdigit():
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-6!")
            continue
            
        Choice = int(choice_str)

        match Choice:
            case 6:
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý vé Rikkei Esports.")
                logging.info("Ticket management system closed.")
                break
            case 1:
                display_tickets(ticket_db)
            case 2:
                book_tickets(ticket_db)
            case 3:
                change_seat(ticket_db)
            case 4:
                cancel_ticket(ticket_db)
            case 5:
                calculate_revenue(ticket_db)
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-6!")