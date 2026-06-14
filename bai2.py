# BÁO CÁO PHÂN TÍCH LỖI
# 1. Giải thích lỗi 'IndexError: tuple index out of range' tại dòng 'r = p[2]':
# Với tuyển thủ "Levi": Dữ liệu đầu vào là một Tuple có 3 phần tử: ("Levi", 120, 2500).
# Trong Python, chỉ số (index) đếm từ 0, nên các vị trí hợp lệ là 0, 1, 2. Dòng lệnh 
# truy cập index 2 hoàn toàn hợp lệ và lấy ra được điểm MMR là 2500.
# Với tuyển thủ "SofM": Dữ liệu API trả về bị lỗi thiếu, chỉ có 2 phần tử: ("SofM", 150).
# Do đó, tuple này chỉ có index 0 và 1. Khi chương trình cố gắng đọc p[2] (vị trí thứ 3),
# hệ thống sẽ ném ra ngoại lệ IndexError vì vượt quá phạm vi và làm sập toàn bộ chương trình.

# 2. Kịch bản sập nguồn tại tuyển thủ "Optimus" (Nếu dữ liệu SofM được sửa):
# Chương trình sẽ tiếp tục chạy qua SofM nhưng sẽ lập tức bị sập ở dòng tính thưởng:
# b = (m * 10) + (int(r) * 0.5)
# Tên lỗi xuất hiện trên Console: ValueError
# Chi tiết lỗi: ValueError: invalid literal for int() with base 10: 'N/A'
# Giải thích: Dữ liệu MMR của Optimus là một chuỗi chữ "N/A". Hàm int() trong Python
# không thể ép kiểu một chuỗi ký tự chữ sang số nguyên, dẫn đến chương trình bị sập.
# 
# 3. Kỹ năng Debug bằng lệnh print():
# Nếu chèn thêm lệnh print("Đang xử lý:", p) ngay dưới dòng for p in ds:, lệnh này
# sẽ in thông tin tuyển thủ hiện tại ra màn hình trước khi thực hiện logic tính toán.
# Khi chương trình bị crash, dòng dữ liệu được in ra cuối cùng chính là nguyên nhân
# gây lỗi (ở đây là SofM hoặc Optimus). Điều này giúp lập trình viên khoanh vùng dữ liệu
# "bẩn" ngay lập tức mà không cần tốn thời gian đoán mò hoặc lục lọi toàn bộ DB.
# 
# 4. Đánh giá Clean Code & Quy tắc đặt tên biến:
# Cách đặt tên biến cũ (ds, p, t, m, r, b) vi phạm nghiêm trọng tiêu chuẩn Clean Code.
# Biến viết tắt một ký tự làm mã nguồn trở nên tối nghĩa, khó bảo trì và dễ gây nhầm lẫn.
# Giải pháp Refactor: Đổi tên thành các biến có nghĩa rõ ràng:
# ds -> player_records          
# t -> player_name       
# r -> mmr_rating
# p  -> record                  
# m -> matches_played    
# b -> bonus_rp


player_records = [
    ("Levi", 120, 2500),     
    ("SofM", 150),            
    ("Optimus", 100, "N/A")   
]

def calculate_bonus(matches_played, mmr_rating):
    """
    Hàm tính toán tiền thưởng RP. 
    Có thể ném ra lỗi ValueError nếu mmr_rating không phải là số hợp lệ.
    """
    return (matches_played * 10) + (int(mmr_rating) * 0.5)

def process_player_bonuses(records):
    """
    Duyệt danh sách hồ sơ tuyển thủ và áp dụng try...except để xử lý ngoại lệ.
    """
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    
    for record in records:
        player_name = record[0] if len(record) > 0 else "Ẩn danh"
        
        try:
            player_name = record[0]
            matches_played = record[1]
            mmr_rating = record[2]
            
            bonus_rp = calculate_bonus(matches_played, mmr_rating)
            
            print(f"Tuyển thủ {player_name} nhận được {bonus_rp} RP")
            
        except IndexError:
            print(f"Tuyển thủ {player_name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue  
            
        except ValueError:
            print(f"Tuyển thủ {player_name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue  

    print("--- HOÀN TẤT ---")

process_player_bonuses(player_records)