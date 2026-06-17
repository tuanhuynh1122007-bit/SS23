from datetime import datetime
from utils.file_helper import create_log_dir
from core.geo_calculator import calculate_distance
from core.time_estimator import predict_eta

# Dữ liệu giả lập các chuyến xe đẩy về từ tổng đài
shipments = [
    {
        "id": "TRK-001", 
        "from_lat": 21.0285, "from_lon": 105.8542, 
        "to_lat": 10.8231, "to_lon": 106.6297, 
        "depart": "2026-06-10 08:00:00", 
        "deadline": "2026-06-11 12:00:00"
    },
    {
        "id": "TRK-002", 
        "from_lat": 21.0285, "from_lon": 105.8542, 
        "to_lat": 16.0544, "to_lon": 108.2022, 
        "depart": "2026-06-10 09:30:00", 
        "deadline": "2026-06-10 15:00:00"
    },
]

def main():
    print("====== HỆ THỐNG ĐIỀU PHỐI RIKKEI LOGISTICS =======")
    
    # 1. Khởi tạo thư mục log an toàn
    create_log_dir("logs")
    print("[INFO] Khởi tạo hệ thống lưu trữ log hành trình... Thành công.")
    print("-" * 75)
    
    # 2. Xử lý từng chuyến xe
    for s in shipments:
        # Tính khoảng cách chính xác theo công thức Haversine
        distance = calculate_distance(s["from_lat"], s["from_lon"], s["to_lat"], s["to_lon"])
        
        # Dự kiến thời gian cập bến (ETA)
        eta = predict_eta(s["depart"], distance, speed=60)
        
        # Đọc thời gian deadline để so sánh
        deadline_time = datetime.strptime(s["deadline"], "%Y-%m-%d %H:%M:%S")
        
        # Kiểm tra trạng thái trễ hạn hay an toàn
        if eta <= deadline_time:
            status = "🟢 AN TOÀN (Kịp tiến độ trước deadline)"
        else:
            # Lấy ra phần giờ:phút:giây của deadline để hiển thị giống mẫu
            deadline_str_time = deadline_time.strftime("%H:%M:%S")
            status = f"🔴 CẢNH BÁO (Trễ hạn! Deadline yêu cầu lúc {deadline_str_time})"
            
        # In kết quả ra Console
        print(f"[CHUYẾN XE {s['id']}]")
        print(f" + Khoảng cách vận chuyển: {distance:.2f} km")
        print(f" + Thời gian khởi hành: {s['depart']}")
        print(f" + Dự kiến cập bến (ETA): {eta.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f" + Trạng thái: {status}")
        print()
        
    print("========================================================")

if __name__ == "__main__":
    main()