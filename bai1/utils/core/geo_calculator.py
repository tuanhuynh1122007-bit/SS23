from math import radians, sin, cos, sqrt, atan2

def calculate_distance(lat1, lon1, lat2, lon2):
    """
    Tính khoảng cách giữa 2 điểm trên mặt cầu (Trái Đất) bằng công thức Haversine (km).
    """
    # Bán kính Trái Đất trung bình là 6371 km
    R = 6371.0

    # Chuyển đổi tọa độ từ độ (Degree) sang radian
    lat1_rad = radians(lat1)
    lon1_rad = radians(lon1)
    lat2_rad = radians(lat2)
    lon2_rad = radians(lon2)

    # Tính độ chênh lệch
    dlat = lat2_rad - lat1_rad
    dlon = lon2_rad - lon1_rad

    # Áp dụng công thức Haversine
    a = sin(dlat / 2)**2 + cos(lat1_rad) * cos(lat2_rad) * sin(dlon / 2)**2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))

    distance = R * c
    return distance