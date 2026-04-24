# File kiểm tra (test) chương trình phân tích văn bản

from text_analysis import tach_van_ban, dem_tong_so_tu, tim_tu_xuat_hien_nhieu_nhat


def test_chương_trình():
    """
    Hàm để kiểm tra chương trình với các ví dụ
    """
    
    # Ví dụ 1
    print("\n" + "="*60)
    print("VÍ DỤ 1")
    print("="*60)
    van_ban_1 = "Xin chào, tôi là một lập trình viên. Tôi rất thích lập trình!"
    print(f"Văn bản: {van_ban_1}")
    
    danh_sach_tu_1 = tach_van_ban(van_ban_1)
    tong_tu_1 = dem_tong_so_tu(danh_sach_tu_1)
    tu_nhieu_nhat_1, so_lan_1 = tim_tu_xuat_hien_nhieu_nhat(danh_sach_tu_1)
    
    print(f"\nDanh sách từ: {danh_sach_tu_1}")
    print(f"Tổng số từ: {tong_tu_1}")
    print(f"Từ xuất hiện nhiều nhất: '{tu_nhieu_nhat_1}' (xuất hiện {so_lan_1} lần)")
    
    # Ví dụ 2
    print("\n" + "="*60)
    print("VÍ DỤ 2")
    print("="*60)
    van_ban_2 = "Python là ngôn ngữ lập trình. Python rất dễ học. Tôi yêu Python!"
    print(f"Văn bản: {van_ban_2}")
    
    danh_sach_tu_2 = tach_van_ban(van_ban_2)
    tong_tu_2 = dem_tong_so_tu(danh_sach_tu_2)
    tu_nhieu_nhat_2, so_lan_2 = tim_tu_xuat_hien_nhieu_nhat(danh_sach_tu_2)
    
    print(f"\nDanh sách từ: {danh_sach_tu_2}")
    print(f"Tổng số từ: {tong_tu_2}")
    print(f"Từ xuất hiện nhiều nhất: '{tu_nhieu_nhat_2}' (xuất hiện {so_lan_2} lần)")
    
    # Ví dụ 3
    print("\n" + "="*60)
    print("VÍ DỤ 3")
    print("="*60)
    van_ban_3 = "Hôm nay là ngày đẹp trời. Tôi đi dạo ở công viên. Công viên rất xanh mát!"
    print(f"Văn bản: {van_ban_3}")
    
    danh_sach_tu_3 = tach_van_ban(van_ban_3)
    tong_tu_3 = dem_tong_so_tu(danh_sach_tu_3)
    tu_nhieu_nhat_3, so_lan_3 = tim_tu_xuat_hien_nhieu_nhat(danh_sach_tu_3)
    
    print(f"\nDanh sách từ: {danh_sach_tu_3}")
    print(f"Tổng số từ: {tong_tu_3}")
    print(f"Từ xuất hiện nhiều nhất: '{tu_nhieu_nhat_3}' (xuất hiện {so_lan_3} lần)")
    
    print("\n" + "="*60 + "\n")


if __name__ == "__main__":
    test_chương_trình()
