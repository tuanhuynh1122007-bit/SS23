import os

def create_log_dir(dir_name="logs"):
    """
    Kiểm tra an toàn xem thư mục đã tồn tại chưa, nếu chưa thì mới tạo.
    Tránh lỗi FileExistsError.
    """
    if not os.path.exists(dir_name):
        os.makedirs(dir_name)
        return True
    return False