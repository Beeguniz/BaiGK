# 📋 Ứng dụng Danh Sách Công Việc (To-do List Application)

## Mô tả
Ứng dụng To-do List là một công cụ giúp người dùng ghi chú và quản lý các công việc cần làm trong ngày một cách hiệu quả.

## Tính năng chính
- ✅ **Thêm công việc mới**: Người dùng có thể nhập các công việc cần làm
- 👀 **Xem danh sách**: Hiển thị danh sách công việc với số thứ tự rõ ràng
- 🗑️ **Xóa công việc**: Xóa một công việc cụ thể theo số thứ tự
- 🧹 **Xóa tất cả**: Xóa toàn bộ danh sách với xác nhận
- 💾 **Lưu vào file**: Ghi đè danh sách công việc vào file `todo_list.txt`
- 📂 **Tải từ file**: Tự động tải danh sách từ file khi khởi động

## Cấu trúc thư mục

```
Bai1/
├── src/
│   ├── __init__.py              # Package initializer
│   └── todo_app.py              # Core application logic
├── data/
│   └── todo_list.txt            # Output file (được tạo tự động)
├── main.py                      # Entry point của ứng dụng
├── README.md                    # Tài liệu hướng dẫn (file này)
└── requirements.txt             # Dependencies
```

## Yêu cầu hệ thống
- Python 3.6 trở lên

## Cài đặt và chạy

### 1. Chuẩn bị môi trường
```bash
# Vào thư mục dự án
cd Bai1

# (Tùy chọn) Tạo virtual environment
python -m venv venv

# (Tùy chọn) Kích hoạt virtual environment
# Trên Windows:
venv\Scripts\activate
# Trên macOS/Linux:
source venv/bin/activate
```

### 2. Chạy ứng dụng
```bash
python main.py
```

## Hướng dẫn sử dụng

Khi chạy ứng dụng, bạn sẽ thấy menu chính với các lựa chọn:

```
1. Thêm công việc mới - Nhập một công việc mới vào danh sách
2. Xem danh sách công việc - Hiển thị tất cả công việc được đánh số
3. Xóa một công việc - Xóa công việc theo số thứ tự
4. Xóa tất cả công việc - Xóa toàn bộ danh sách (cần xác nhận)
5. Lưu danh sách vào file - Ghi danh sách vào todo_list.txt
6. Thoát ứng dụng - Thoát chương trình
```

### Ví dụ sử dụng:

```
📌 Nhập lựa chọn (1-6): 1
✏️  Nhập công việc cần làm: Mua đồ ăn sáng
✓ Đã thêm: Mua đồ ăn sáng

📌 Nhập lựa chọn (1-6): 1
✏️  Nhập công việc cần làm: Gửi báo cáo
✓ Đã thêm: Gửi báo cáo

📌 Nhập lựa chọn (1-6): 2
==================================================
📋 DANH SÁCH CÔNG VIỆC CẦN LÀM
==================================================
1. Mua đồ ăn sáng
2. Gửi báo cáo
==================================================

📌 Nhập lựa chọn (1-6): 5
✓ Đã lưu danh sách vào data/todo_list.txt
```

## Nội dung file todo_list.txt

Sau khi lưu, file `todo_list.txt` sẽ chứa danh sách được đánh số:

```
1. Mua đồ ăn sáng
2. Gửi báo cáo
3. Họp với nhóm
4. Viết tài liệu
```

## Tính năng bổ sung
- 🔄 **Tự động tải dữ liệu**: Khi khởi động, ứng dụng tự động tải danh sách từ file nếu tồn tại
- 🛡️ **Xác nhận thao tác**: Các thao tác xóa yêu cầu xác nhận từ người dùng
- ⚠️ **Xử lý lỗi**: Ứng dụng xử lý lỗi input một cách graceful
- 🌍 **Hỗ trợ tiếng Việt**: Giao diện hoàn toàn tiếng Việt

## Mã nguồn

### Cấu trúc mã
- **src/todo_app.py**: Chứa class `TodoApp` với tất cả logic ứng dụng
- **main.py**: Giao diện người dùng (CLI) và vòng lặp chính

### Design Patterns
- **Object-Oriented Programming (OOP)**: Sử dụng class để tổ chức code
- **Separation of Concerns**: Logic ứng dụng tách biệt với giao diện
- **Error Handling**: Xử lý ngoại lệ thích hợp

## Phát triển tiếp

Các tính năng có thể được thêm vào trong tương lai:
- [ ] Lọc công việc theo mức độ ưu tiên
- [ ] Đánh dấu công việc là hoàn thành
- [ ] Tìm kiếm công việc
- [ ] Giao diện đồ họa (GUI)
- [ ] Lưu trữ dữ liệu với database

## Giấy phép
Dự án này được phân phối dưới giấy phép MIT.

## Tác giả
Phú Đức Quý
