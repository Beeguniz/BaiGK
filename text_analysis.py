# Bài 2: Phân tích và thống kê văn bản
# Chương trình phân tích văn bản: tách từ, đếm từ, tìm từ xuất hiện nhiều nhất

import string
from collections import Counter


def tach_van_ban(van_ban):
    """
    Tách đoạn văn bản thành danh sách các từ riêng biệt
    (bỏ qua dấu câu cơ bản như phẩy, chấm)
    
    Args:
        van_ban (str): Đoạn văn bản cần tách
        
    Returns:
        list: Danh sách các từ
    """
    # Xóa dấu câu cơ bản
    dau_cau = string.punctuation
    van_ban_sach = ""
    
    for ky_tu in van_ban:
        if ky_tu not in dau_cau:
            van_ban_sach += ky_tu
    
    # Tách thành các từ và chuyển thành chữ thường
    danh_sach_tu = van_ban_sach.split()
    danh_sach_tu = [tu.lower() for tu in danh_sach_tu]
    
    return danh_sach_tu


def dem_tong_so_tu(danh_sach_tu):
    """
    Đếm tổng số từ trong danh sách
    
    Args:
        danh_sach_tu (list): Danh sách các từ
        
    Returns:
        int: Tổng số từ
    """
    return len(danh_sach_tu)


def tim_tu_xuat_hien_nhieu_nhat(danh_sach_tu):
    """
    Tìm từ xuất hiện nhiều nhất trong danh sách
    (không phân biệt chữ hoa, chữ thường)
    
    Args:
        danh_sach_tu (list): Danh sách các từ
        
    Returns:
        tuple: (từ xuất hiện nhiều nhất, số lần xuất hiện)
    """
    if not danh_sach_tu:
        return None, 0
    
    # Sử dụng Counter để đếm tần suất từ
    tong_thong_ke = Counter(danh_sach_tu)
    tu_nhieu_nhat, so_lan = tong_thong_ke.most_common(1)[0]
    
    return tu_nhieu_nhat, so_lan


def in_thong_ke(van_ban, danh_sach_tu, tong_tu, tu_nhieu_nhat, so_lan):
    """
    In kết quả thống kê
    """
    print("\n" + "="*60)
    print("KẾT QUẢ PHÂN TÍCH VĂN BẢN")
    print("="*60)
    print(f"\nVăn bản gốc: {van_ban}")
    print(f"\nDanh sách từ: {danh_sach_tu}")
    print(f"\nTổng số từ: {tong_tu}")
    print(f"\nTừ xuất hiện nhiều nhất: '{tu_nhieu_nhat}' (xuất hiện {so_lan} lần)")
    print("="*60 + "\n")


def main():
    """
    Hàm chính để chạy chương trình
    """
    print("="*60)
    print("CHƯƠNG TRÌNH PHÂN TÍCH VĂN BẢN")
    print("="*60)
    
    # Lấy đầu vào từ người dùng
    print("\nNhập một đoạn văn bản (khoảng 2-3 câu):")
    van_ban = input(">> ")
    
    # Kiểm tra nếu văn bản trống
    if not van_ban.strip():
        print("Lỗi: Vui lòng nhập một đoạn văn bản!")
        return
    
    # Tách văn bản thành từ
    danh_sach_tu = tach_van_ban(van_ban)
    
    # Kiểm tra nếu không có từ nào
    if not danh_sach_tu:
        print("Lỗi: Không tìm thấy từ nào trong văn bản!")
        return
    
    # Đếm tổng số từ
    tong_tu = dem_tong_so_tu(danh_sach_tu)
    
    # Tìm từ xuất hiện nhiều nhất
    tu_nhieu_nhat, so_lan = tim_tu_xuat_hien_nhieu_nhat(danh_sach_tu)
    
    # In kết quả
    in_thong_ke(van_ban, danh_sach_tu, tong_tu, tu_nhieu_nhat, so_lan)


if __name__ == "__main__":
    main()
