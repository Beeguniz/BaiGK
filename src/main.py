import matplotlib.pyplot as plt
import os

def run_inventory_manager():
    # 1. Khởi tạo dữ liệu tồn kho ban đầu
    inventory = {
        'Balo': 150, 
        'Tui xach': 80, 
        'Vali': 120
    }

    print("--- CHƯƠNG TRÌNH QUẢN LÝ KHO HÀNG ---")

    # 2. Cập nhật mặt hàng mới 'Vi da' từ bàn phím
    try:
        new_quantity = int(input("Nhập số lượng nhập kho cho 'Vi da': "))
        inventory['Vi da'] = new_quantity
    except ValueError:
        print("Lỗi: Số lượng phải là số nguyên. Đã đặt mặc định là 0.")
        inventory['Vi da'] = 0

    # 3. Cập nhật số lượng 'Balo' (giảm 30 đơn vị do xuất kho)
    if 'Balo' in inventory:
        inventory['Balo'] -= 30
        print("=> Đã cập nhật: Xuất kho 30 Balo (Còn lại: 120).")
    else:
        print("=> Thông báo: Không tìm thấy mặt hàng Balo trong hệ thống.")

    # Hiển thị dữ liệu tổng hợp sau khi cập nhật
    print("\nTrạng thái kho hiện tại:")
    for item, qty in inventory.items():
        print(f"- {item}: {qty}")

    # 4. Vẽ biểu đồ tròn (Pie chart)
    labels = list(inventory.keys())
    sizes = list(inventory.values())
    
    # Chọn bảng màu nhẹ nhàng
    colors = ['#ff9999', '#66b3ff', '#99ff99', '#ffcc99']

    plt.figure(figsize=(10, 7))
    
    # Vẽ biểu đồ tròn
    plt.pie(
        sizes, 
        labels=labels, 
        autopct='%1.1f%%',   # Hiển thị phần trăm với 1 chữ số thập phân
        startangle=140,      # Xoay góc bắt đầu để đẹp hơn
        colors=colors, 
        shadow=True,         # Đổ bóng cho biểu đồ
        explode=[0.1 if x == 'Balo' else 0 for x in labels] # Tách rời miếng bánh 'Balo' để làm nổi bật
    )

    plt.title('BIỂU ĐỒ TỶ TRỌNG HÀNG TỒN KHO')
    plt.axis('equal')        # Đảm bảo biểu đồ là hình tròn tuyệt đối
    
    print("\nĐang khởi tạo biểu đồ... Vui lòng kiểm tra cửa sổ mới.")
    plt.show()

if __name__ == "__main__":
    # Đảm bảo môi trường làm việc sạch sẽ
    if not os.path.exists('data'):
        os.makedirs('data')
        
    run_inventory_manager()