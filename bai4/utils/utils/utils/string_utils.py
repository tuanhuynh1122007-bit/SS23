def normalize_student_names(records):
    """
    Chuẩn hóa tên sinh viên: Xóa khoảng trắng thừa, viết hoa chữ cái đầu tiên.
    """
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("\n--- CHUẨN HÓA TÊN SINH VIÊN ---")
    for student in records:
        raw_name = student["name"]
        # Tách chuỗi theo khoảng trắng rồi nối lại để triệt tiêu toàn bộ khoảng trắng thừa
        clean_name = " ".join(raw_name.split())
        # Chuyển đổi thành dạng chuẩn viết hoa chữ cái đầu từ
        normalized_name = clean_name.title()
        
        # Cập nhật trực tiếp lại vào cơ sở dữ liệu nền tảng
        student["name"] = normalized_name
        print(f"{student['student_id']}: {student['name']}")
        
    print(">> Đã chuẩn hóa toàn bộ tên sinh viên.")