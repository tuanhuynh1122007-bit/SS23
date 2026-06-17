import math

def display_logistics(flight_list):
    """
    Chức năng 1: Hiển thị lịch trình và tính số thùng nước khoáng dự phòng 
    (Cứ 10 hành khách cần 1 thùng, làm tròn lên).
    """
    print("\n----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    if not flight_list:
        print("Hiện tại chưa có chuyến bay nào trong hệ thống.")
        return
        
    for idx, flight in enumerate(flight_list, start=1):
        passengers = flight["passengers"]
        # Quy tắc: 10 hành khách = 1 thùng, làm tròn lên bằng math.ceil
        water_blocks = math.ceil(passengers / 10)
        
        print(f"{idx}. Mã: {flight['flight_id']} | "
              f"Khởi hành: {flight['depart_time']} | "
              f"Số khách: {passengers:<3} | "
              f"Dự phòng: {water_blocks} thùng nước.")