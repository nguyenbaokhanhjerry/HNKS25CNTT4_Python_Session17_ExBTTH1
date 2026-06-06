# Phân tích Input / Output
# Hàm clean_logs(raw_input)
# Input
# raw_input: Chuỗi log thô do người dùng nhập
# Output
# Trả về danh sách log đã được làm sạch
# Loại bỏ ký tự đặc biệt ! @ # $
# Tách log bằng dấu ;
# Hàm filter_danger_logs()
# Input
# Không có tham số
# Sử dụng biến toàn cục raw_logs
# Output
# Trả về danh sách log nguy hiểm
# Lọc các log chứa ERROR hoặc CRITICAL bằng List Comprehension
# Hàm mask_ip_logs()
# Input
# Không có tham số
# Sử dụng biến toàn cục processed_logs
# Output
# Trả về danh sách log đã mã hóa IP
# Chuyển IP dạng 192.168.1.1 thành 192.168.*.*
# Hàm display_danger_logs()
# Input
# Không có tham số
# Sử dụng biến toàn cục processed_logs
# Output
# Không trả về dữ liệu
# Hiển thị các log nguy hiểm ra màn hình
# Hàm main()
# Input
# Không có tham số
# Output
# Không trả về dữ liệu
# Hiển thị menu và điều hướng chức năng
# Phân tích maketrans() và translate()
# str.maketrans() tạo ra một bảng mapping (bảng ánh xạ)
# dùng để xác định ký tự nào sẽ bị xóa hoặc thay thế.
# Ví dụ:
# table = str.maketrans("", "", "!@#$")
# Bảng mapping được tạo sẽ tương đương:
# {
#     '!': None,
#     '@': None,
#     '#': None,
#     '$': None
# }
# Sau đó translate() sử dụng bảng mapping này
# để xử lý toàn bộ chuỗi trong một lần duyệt.
# Ví dụ:
# text = "ERR!OR Failed@ login#"
# result = text.translate(table)
# Kết quả:
# "ERROR Failed login"
# Ưu điểm:
# translate() chỉ quét chuỗi một lần.
# Trong khi dùng nhiều lần replace() hoặc vòng lặp for
# sẽ phải quét lại chuỗi nhiều lần.
# Vì vậy translate() có tốc độ xử lý nhanh hơn,
# đặc biệt hiệu quả khi làm sạch số lượng lớn log hệ thống.


raw_logs = []
processed_logs = []
def clean_logs(raw_input):
    """
    Làm sạch dữ liệu log:
    - Loại bỏ ký tự đặc biệt ! @ # $
    - Tách log bằng dấu ;
    """
    table = str.maketrans("", "", "!@#$")
    cleaned_text = raw_input.translate(table)
    logs = [log.strip() for log in cleaned_text.split(";") if log.strip() != ""]
    return logs
def filter_danger_logs():
    """
    Lọc các log chứa ERROR hoặc CRITICAL bằng List Comprehension.
    """
    global processed_logs
    processed_logs = [
        log for log in raw_logs
        if "ERROR" in log.upper() or "CRITICAL" in log.upper()
    ]
    return processed_logs
def mask_ip_logs():
    """
    Mã hóa địa chỉ IP bằng cách thay 2 octet cuối thành *.*
    """
    masked_logs = []
    for log in processed_logs:
        words = log.split()
        for i in range(len(words)):
            if "." in words[i]:
                ip_parts = words[i].split(".")
                if len(ip_parts) == 4:
                    words[i] = ".".join(ip_parts[:2] + ["*", "*"])
        masked_logs.append(" ".join(words))
    return masked_logs
def display_danger_logs():
    """
    Hiển thị danh sách log nguy hiểm.
    """
    if len(processed_logs) == 0:
        print("Không tìm thấy cảnh báo nguy hiểm.")
        return
    print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
    for log in processed_logs:
        print("-", log)
def main():
    global raw_logs
    while True:
        print("============= SECURITY LOG ANALYZER =============")
        print("1. Nhập và làm sạch dữ liệu Log thô")
        print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
        print("3. Mã hóa địa chỉ IP (Masking)")
        print("4. Đóng hệ thống")
        print("=================================================")
        choice = input("Chọn chức năng (1-4): ")
        match choice:
            case "1":
                print("--- NẠP DỮ LIỆU LOG ---")
                raw_input_logs = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")
                raw_logs = clean_logs(raw_input_logs)
                print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")
            case "2":
                print("--- LỌC CẢNH BÁO ---")
                if len(raw_logs) == 0:
                    print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
                else:
                    filter_danger_logs()
                    display_danger_logs()
            case "3":
                print("--- MÃ HÓA IP ---")
                if len(raw_logs) == 0:
                    print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
                else:
                    masked_logs = mask_ip_logs()
                    print("Báo cáo log an toàn:")
                    for i in range(len(masked_logs)):
                        print(f"{i + 1}. {masked_logs[i]}")
            case "4":
                print("Đóng hệ thống thành công!")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 4.")
main()