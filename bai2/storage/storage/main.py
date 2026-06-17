from storage.disk_manager import calculate_disk_blocks
from storage.io_helper import safe_create_dir
from analytics.time_validator import parse_and_inspect_date

# Danh sách dữ liệu thô từ phòng hậu kỳ (Tên biến chuẩn snake_case)
raw_files = [
    {"filename": "pod_ep1.mp3", "size_bytes": 4500, "duration_sec": 180, "upload_at": "2026-06-10"},
    {"filename": "movie_trailer.mp4", "size_bytes": 105000, "duration_sec": 145, "upload_at": "2026-06-31"}, # Ngày lỗi
    {"filename": "clip_short.mp4", "size_bytes": 8200, "duration_sec": 15, "upload_at": "2026-05-15"}
]

def main():
    print("======== HỆ THỐNG QUẢN LÝ LƯU TRỮ RIKKEI MEDIA ======")
    
    # Khởi tạo hạ tầng an toàn
    base_vault_dir = "media_vault"
    safe_create_dir(base_vault_dir)
    print("[SYSTEM] Kiểm tra hạ tầng lưu trữ... Hoàn tất.")
    print("-" * 75)
    
    success_count = 0
    total_files = len(raw_files)
    
    for file_info in raw_files:
        filename = file_info["filename"]
        size_bytes = file_info["size_bytes"]
        upload_at = file_info["upload_at"]
        
        print(f"[TỆP TIN: {filename}]")
        
        # Kiểm tra và phân loại ngày tháng
        validated_date = parse_and_inspect_date(upload_at)
        
        if validated_date is None:
            print(f" + Trạng thái phân loại: 🔴 THẤT BẠI (Lỗi: Định dạng ngày upload '{upload_at}' không tồn tại)")
            print()
            continue
            
        # Tính toán số block phân vùng ổ đĩa
        allocated_blocks = calculate_disk_blocks(size_bytes)
        
        # Xác định định dạng để tạo thư mục lưu trữ tương ứng (video/audio)
        file_extension = filename.split(".")[-1].lower()
        media_type = "video" if file_extension == "mp4" else "audio"
        
        # Tạo cấu trúc thư mục phân loại: media_vault/{media_type}
        target_dir = f"{base_vault_dir}/{media_type}"
        safe_create_dir(target_dir)
        
        # Hiển thị báo cáo kết quả
        print(f" + Dung lượng thực tế: {size_bytes:,} Bytes")
        print(f" + Số khối phân vùng (4KB Block): {allocated_blocks} Blocks")
        print(f" + Trạng thái phân loại: 🟢 HỢP LỆ (Lưu trữ vào thư mục '{media_type}')")
        print()
        
        success_count += 1
        
    print("========================================================")
    print(f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý {success_count}/{total_files} tệp tin thành công. Hệ thống ổn định.")

if __name__ == "__main__":
    main()