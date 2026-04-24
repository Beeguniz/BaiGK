# 🏥 Công Cụ Tính Chỉ Số Khối Cơ Thể (BMI)

## 📋 Mô Tả
Chương trình Python tính toán chỉ số khối cơ thể (BMI - Body Mass Index) dựa trên chiều cao và cân nặng của người dùng, kèm theo phân loại kết quả và xử lý lỗi toàn diện.

## 🎯 Tính Năng
- ✅ Tính chỉ số BMI theo công thức chuẩn: **BMI = Cân nặng (kg) / [Chiều cao (m)]²**
- ✅ Phân loại kết quả thành 3 nhóm:
  - 🟡 **Gầy** (< 18.5)
  - 🟢 **Bình thường** (18.5 - 24.9)
  - 🔴 **Thừa cân** (≥ 25)
- ✅ Xử lý lỗi nhập liệu (nhập chữ thay vì số)
- ✅ Xử lý lỗi chia cho 0 (chiều cao = 0)
- ✅ Giao diện thân thiện, dễ sử dụng

## 🔧 Yêu Cầu
- Python 3.6 trở lên

## 📥 Cách Sử Dụng

### Chạy chương trình:
```bash
python tinh_chi_so_bmi.py
```

### Nhập dữ liệu:
1. Nhập cân nặng (kg) - ví dụ: 70
2. Nhập chiều cao (m) - ví dụ: 1.75

### Ví dụ Output:
```
==================================================
CÔNG CỤ TÍNH CHỈ SỐ KHỐI CƠ THỀ (BMI)
==================================================
Nhập cân nặng (kg): 70
Nhập chiều cao (m): 1.75

==================================================
Cân nặng: 70.0 kg
Chiều cao: 1.75 m
Chỉ số BMI: 22.86
==================================================
🟢 Phân loại: BÌNH THƯỜNG
==================================================
```

## 🛡️ Xử Lý Lỗi

### 1. Nhập chữ thay vì số
```
Nhập cân nặng (kg): abc
❌ Lỗi: Vui lòng nhập số hợp lệ (không nhập chữ)!
   Ví dụ: 70 (cho cân nặng), 1.75 (cho chiều cao)
```

### 2. Chiều cao bằng 0 (ZeroDivisionError)
```
Nhập cân nặng (kg): 70
Nhập chiều cao (m): 0
❌ Lỗi: Chiều cao không thể bằng 0!
```

## 📊 Bảng Phân Loại BMI

| Chỉ Số BMI | Phân Loại | Biểu Tượng |
|-----------|----------|----------|
| < 18.5 | Gầy | 🟡 |
| 18.5 - 24.9 | Bình thường | 🟢 |
| ≥ 25 | Thừa cân | 🔴 |

## 📝 Công Thức Toán Học

$$\text{BMI} = \frac{\text{Cân nặng (kg)}}{[\text{Chiều cao (m)}]^2}$$

## 🧪 Test Cases

### Test 1: Đầu vào hợp lệ
- **Input:** Cân nặng = 70 kg, Chiều cao = 1.75 m
- **Output:** BMI = 22.86, Phân loại: BÌNH THƯỜNG ✓

### Test 2: Lỗi định dạng (ValueError)
- **Input:** Cân nặng = "abc"
- **Output:** Thông báo lỗi xử lý ValueError ✓

### Test 3: Lỗi chia cho 0 (ZeroDivisionError)
- **Input:** Cân nặng = 70 kg, Chiều cao = 0 m
- **Output:** Thông báo lỗi xử lý ZeroDivisionError ✓

## 📂 Cấu Trúc Tập Tin
```
Bai3/
├── tinh_chi_so_bmi.py    # File chương trình chính
└── README.md             # File hướng dẫn này
```

## 👨‍💻 Tác Giả
Phú Đức Quý

## 📄 Ghi Chú
- Chương trình sử dụng `try-except` để xử lý tất cả các trường hợp lỗi có thể xảy ra
- BMI là một chỉ số được sử dụng phổ biến để đánh giá tình trạng cân nặng của một người
- Kết quả BMI chỉ mang tính tham khảo và không thay thế cho tư vấn của bác sĩ

---
**Phiên bản:** 1.0  
**Ngày tạo:** 2026-04-24
