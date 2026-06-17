import random
import string

def generate_assignment_code():
    """
    Sinh ngẫu nhiên mã bài tập theo cấu trúc quy chuẩn: PY-[4 ký tự hoa hoặc số]
    """
    # Tập hợp các ký tự gồm chữ cái in hoa và chữ số từ 0-9
    pool = string.ascii_uppercase + string.digits
    # Lấy ngẫu nhiên ra 4 ký tự từ tập hợp pool
    random_chars = "".join(random.choices(pool, k=4))
    return f"PY-{random_chars}"