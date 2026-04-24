# Chương trình tính chỉ số khối cơ thể (BMI)
# BMI = Cân nặng (kg) / [Chiều cao (m)]²

def tinh_bmi():
    """
    Hàm tính chỉ số BMI và phân loại kết quả
    """
    print("=" * 50)
    print("CÔNG CỤ TÍNH CHỈ SỐ KHỐI CƠ THỂ (BMI)")
    print("=" * 50)
    
    try:
        # Nhập cân nặng
        can_nang_str = input("Nhập cân nặng (kg): ")
        can_nang = float(can_nang_str)
        
        # Nhập chiều cao
        chieu_cao_str = input("Nhập chiều cao (m): ")
        chieu_cao = float(chieu_cao_str)
        
        # Tính BMI - xử lý lỗi chia cho 0
        try:
            bmi = can_nang / (chieu_cao ** 2)
        except ZeroDivisionError:
            print("❌ Lỗi: Chiều cao không thể bằng 0!")
            return
        
        # Phân loại kết quả
        print("\n" + "=" * 50)
        print(f"Cân nặng: {can_nang} kg")
        print(f"Chiều cao: {chieu_cao} m")
        print(f"Chỉ số BMI: {bmi:.2f}")
        print("=" * 50)
        
        if bmi < 18.5:
            phan_loai = "GẦY"
            emoji = "🟡"
        elif 18.5 <= bmi < 25:
            phan_loai = "BÌNH THƯỜNG"
            emoji = "🟢"
        else:  # bmi >= 25
            phan_loai = "THỪA CÂN"
            emoji = "🔴"
        
        print(f"{emoji} Phân loại: {phan_loai}")
        print("=" * 50)
        
    except ValueError:
        print("❌ Lỗi: Vui lòng nhập số hợp lệ (không nhập chữ)!")
        print("   Ví dụ: 70 (cho cân nặng), 1.75 (cho chiều cao)")
    except Exception as e:
        print(f"❌ Lỗi không mong đợi: {e}")


if __name__ == "__main__":
    tinh_bmi()
