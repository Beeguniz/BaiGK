# Bài 2: Phân tích và thống kê văn bản

## 📋 Mô tả bài tập

Chương trình phân tích văn bản ngắn (2-3 câu) để:
1. **Tách từ**: Chia đoạn văn bản thành danh sách các từ riêng biệt (bỏ qua dấu câu)
2. **Đếm từ**: Tính tổng số từ trong văn bản
3. **Tìm từ phổ biến**: Xác định từ xuất hiện nhiều nhất (không phân biệt chữ hoa/thường)

---

## 🚀 Cách sử dụng

### 1. Chạy chương trình chính
```bash
python text_analysis.py
```
- Chương trình sẽ yêu cầu nhập một đoạn văn bản
- Nhập vào khoảng 2-3 câu có dấu câu
- Chương trình sẽ hiển thị kết quả phân tích

**Ví dụ nhập:**
```
Xin chào, tôi là lập trình viên. Tôi rất thích lập trình!
```

**Kết quả:**
```
============================================================
KẾT QUẢ PHÂN TÍCH VĂN BẢN
============================================================

Văn bản gốc: Xin chào, tôi là lập trình viên. Tôi rất thích lập trình!

Danh sách từ: ['xin', 'chào', 'tôi', 'là', 'lập', 'trình', 'viên', 'tôi', 'rất', 'thích', 'lập', 'trình']

Tổng số từ: 12

Từ xuất hiện nhiều nhất: 'lập' (xuất hiện 2 lần)
============================================================
```

### 2. Chạy file kiểm tra
```bash
python test_text_analysis.py
```
- Chạy với 3 ví dụ được xây dựng sẵn
- Giúp hiểu rõ hơn cách chương trình hoạt động

---

## 📝 Cấu trúc các hàm

### `tach_van_ban(van_ban)`
**Mục đích**: Tách văn bản thành danh sách từ
- **Đầu vào**: Chuỗi văn bản (str)
- **Đầu ra**: Danh sách các từ (list)
- **Xử lý**:
  - Loại bỏ dấu câu cơ bản (`,`, `.`, `!`, `?`, `;`, `:`)
  - Chuyển toàn bộ từ thành chữ thường
  - Tách bằng khoảng trắng

### `dem_tong_so_tu(danh_sach_tu)`
**Mục đích**: Đếm số lượng từ
- **Đầu vào**: Danh sách từ (list)
- **Đầu ra**: Số nguyên (int)
- **Xử lý**: Trả về độ dài của danh sách

### `tim_tu_xuat_hien_nhieu_nhat(danh_sach_tu)`
**Mục đích**: Tìm từ phổ biến nhất
- **Đầu vào**: Danh sách từ (list)
- **Đầu ra**: Tuple `(từ, số lần xuất hiện)`
- **Xử lý**: Sử dụng `Counter` từ thư viện `collections` để đếm tần suất

---

## 🔧 Các dấu câu được loại bỏ

```
! " # $ % & ' ( ) * + , - . / : ; < = > ? @ [ \ ] ^ _ ` { | } ~
```

---

## 💡 Ví dụ chi tiết

### Ví dụ 1: Đơn giản
**Input**: `Xin chào. Tôi là học sinh.`
- Danh sách từ: `['xin', 'chào', 'tôi', 'là', 'học', 'sinh']`
- Tổng số từ: `6`
- Từ nhiều nhất: (không có từ nào lặp lại) → từ đầu tiên

### Ví dụ 2: Có từ lặp lại
**Input**: `Python rất tuyệt vời. Tôi yêu Python!`
- Danh sách từ: `['python', 'rất', 'tuyệt', 'vời', 'tôi', 'yêu', 'python']`
- Tổng số từ: `7`
- Từ nhiều nhất: `'python'` (xuất hiện 2 lần)

---

## ✅ Kiểm tra lỗi

| Trường hợp | Xử lý |
|-----------|-------|
| Nhập rỗng | Hiển thị thông báo lỗi |
| Chỉ dấu câu | Hiển thị thông báo lỗi |
| Chữ hoa/thường | Chuyển thành chữ thường trước xử lý |
| Nhiều khoảng trắng | Tự động bỏ qua |

---

## 📚 Thư viện sử dụng

- **string**: Danh sách dấu câu
- **collections.Counter**: Đếm tần suất xuất hiện

---

## 🎯 Yêu cầu bài tập - Đã hoàn thành

✅ Tách đoạn văn bản thành danh sách từ (bỏ qua dấu câu)
✅ Đếm tổng số từ
✅ Tìm từ xuất hiện nhiều nhất (không phân biệt chữ hoa/thường)
✅ Giao diện thân thiện người dùng
✅ Xử lý lỗi cơ bản

---

**Tác giả**: Phú Đức Quý
**Ngôn ngữ**: Python 3.6+
**Ngày tạo**: 2026
