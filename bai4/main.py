from datetime import datetime
import colorama
from colorama import Fore, Style
from utils.score_utils import calculate_average, classify_student

# Khởi tạo thư viện colorama để hiển thị màu sắc đa nền tảng
colorama.init(autoreset=True)

def display_student_scores(records):
    """
    Hiển thị thông tin danh sách điểm kèm ĐTB và học lực phân loại của sinh viên.
    """
    if not records: # Bẫy dữ liệu 1: Hệ thống rỗng
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("\n--- DANH SÁCH ĐIỂM SINH VIÊN ---")
    for idx, student in enumerate(records, start=1):
        avg = calculate_average(student["scores"])
        rank = classify_student(avg)
        
        # Định dạng canh lề chữ trái thọc sâu để giao diện cân đối khi hiển thị tên dài ngắn khác nhau
        print(f"{idx}. [{student['student_id']}] {student['name']:<15} | Điểm: {str(student['scores']):<20} | ĐTB: {avg:.2f} - {rank}")
    print("-" * 33)

def export_learning_report(records):
    """
    Thống kê dữ liệu, xuất file báo cáo văn bản txt và dùng colorama in màu thông báo thành công.
    """
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("\n--- XUẤT BÁO CÁO HỌC TẬP ---")
    total_students = len(records)
    passed_students = 0
    failed_students = 0

    for student in records:
        avg = calculate_average(student["scores"])
        if avg >= 5.0:
            passed_students += 1
        else:
            failed_students += 1

    print(f"Tổng số sinh viên: {total_students}")
    print(f"Số sinh viên đạt yêu cầu: {passed_students}")
    print(f"Số sinh viên cần cải thiện: {failed_students}")

    # Tiến hành ghi xuất dữ liệu ra Production File .txt
    filename = "learning_report.txt"
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(filename, "w", encoding="utf-8") as file:
        file.write("==================================================\n")
        file.write("           BÁO CÁO KẾT QUẢ HỌC TẬP                 \n")
        file.write(f"Thời gian khởi tạo: {current_time}\n")
        file.write("==================================================\n\n")
        file.write(f"- Tổng số lượng học viên: {total_students}\n")
        file.write(f"- Số học viên đạt yêu cầu (ĐTB >= 5.0): {passed_students}\n")
        file.write(f"- Số học viên cần cải thiện (ĐTB < 5.0): {failed_students}\n\n")
        file.write("--------------------------------------------------\n")
        file.write("Chi tiết bảng điểm:\n")
        for student in records:
            avg = calculate_average(student["scores"])
            rank = classify_student(avg)
            file.write(f"[{student['student_id']}] - {student['name']} - ĐTB: {avg:.2f} -> Loại: {rank}\n")
        file.write("\n=== Hệ thống kết xuất dữ liệu tự động Rikkei Academy ===")

    # Sử dụng module thứ ba colorama hiển thị thông tin chữ xanh lá cây (Fore.GREEN) rực rỡ chuyên nghiệp
    print(Fore.GREEN + f">> Đã xuất báo cáo ra file {filename}" + Style.RESET_ALL)


