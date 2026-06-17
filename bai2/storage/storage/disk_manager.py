import math

def calculate_disk_blocks(size_bytes, block_size=4096):
    """
    Tính chính xác số lượng block ổ đĩa tiêu tốn bằng cách làm tròn lên.
    """
    if size_bytes <= 0:
        return 0
    return math.ceil(size_bytes / block_size)