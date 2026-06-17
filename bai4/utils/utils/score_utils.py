def calculate_average(scores):
    """
    Tính điểm trung bình của sinh viên và lọc bỏ các giá trị lỗi dữ liệu không phải là số.
    """
    if not scores: # Bẫy điểm rỗng []
        return 0.0
        
    valid_scores = []
    for score in scores:
        # Kiểm tra xem điểm có phải kiểu dữ liệu số thực hoặc số nguyên không
        if isinstance(score, (int, float)):
            valid_scores.append(score)
            
    if not valid_scores: # Nếu sau khi lọc không còn điểm nào hợp lệ
        return 0.0
        
    return sum(valid_scores) / len(valid_scores)

def classify_student(average):
    """
    Phân loại học lực dựa trên Điểm trung bình (ĐTB).
    """
    if average >= 8.0:
        return "Giỏi"
    elif average >= 6.5:
        return "Khá"
    elif average >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"