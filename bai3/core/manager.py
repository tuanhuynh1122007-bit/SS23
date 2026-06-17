from datetime import datetime

def check_duplicate_id(flight_id, flight_list):
    """
    Hàm trợ giúp kiểm tra trùng lặp mã chuyến bay (bẫy dữ liệu 1).
    """
    cleaned_id = flight_id.strip().upper()
    for flight in flight_list:
        if flight["flight_id"] == cleaned_id:
            return True
    return False

def add_new_flight(flight_list):
    """
    Chức năng 2: Tiếp nhận và chuẩn hóa thông tin chuyến bay mới.
    """
    print("\n----- TIẾP NHẬN CHUYẾN BAY MỚI -----")
    
    raw_id = input("Nhập mã chuyến bay: ")
    if check_duplicate_id(raw_id, flight_list):
        print(f"🔴 Lỗi: Mã chuyến bay '{raw_id.strip().upper()}' đã tồn tại trên hệ thống!")
        return

    try:
        passengers = int(input("Nhập số lượng hành khách: "))
        if passengers < 0:
            print("🔴 Lỗi: Số lượng hành khách không thể là số âm!")
            return
    except ValueError:
        print("🔴 Lỗi: Số lượng hành khách phải là một số nguyên!")
        return

    depart_time_str = input("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ").strip()
    # Bẫy 2: Kiểm tra định dạng ngày tháng đầu vào
    try:
        datetime.strptime(depart_time_str, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        print("🔴 Sai định dạng thời gian! Vui lòng nhập đúng chuẩn YYYY-MM-DD HH:MM:SS")
        return

    try:
        duration_min = int(input("Nhập số phút bay: "))
        if duration_min <= 0:
            print("🔴 Lỗi: Số phút bay phải lớn hơn 0!")
            return
    except ValueError:
        print("🔴 Lỗi: Số phút bay phải là một số nguyên!")
        return

    # Thêm chuyến bay mới sau khi đã vượt qua các bước bẫy lỗi
    new_flight = {
        "flight_id": raw_id.strip().upper(),
        "passengers": passengers,
        "depart_time": depart_time_str,
        "duration_min": duration_min
    }
    flight_list.append(new_flight)
    print(f">> Thêm chuyến bay {new_flight['flight_id']} thành công!")