# Mini Hangman Game (Trò chơi đoán chữ cái)

## Mô tả (Description)

Một trò chơi đoán từ cơ bản trong Python. Máy tính chọn ngẫu nhiên một từ từ danh sách và người chơi phải đoán từng chữ cái cho đến khi tìm ra toàn bộ từ hoặc hết lượt sai.

## Yêu cầu (Requirements)

- ✅ Hiển thị độ dài của từ bí mật dưới dạng dấu gạch ngang (_ _ _ _)
- ✅ Người chơi đoán từng chữ cái
- ✅ Nếu đoán đúng, chữ cái sẽ hiện lên
- ✅ Nếu đoán sai, mất một lượt (tối đa 5 lượt sai)
- ✅ Ghi nhận thời gian hoàn thành và số lượt sai còn lại vào file

## Cách chơi (How to Play)

1. **Chạy chương trình:**
   ```bash
   python hangman.py
   ```

2. **Quan sát từ bí mật:**
   - Từ được hiển thị dưới dạng dấu gạch ngang
   - Ví dụ: `_ _ _ _ _` (5 chữ cái)

3. **Đoán chữ cái:**
   - Nhập một chữ cái tại một thời điểm
   - Nếu đúng: chữ cái xuất hiện trong từ
   - Nếu sai: giảm lượt sai còn lại

4. **Điều kiện chiến thắng/thua:**
   - **Chiến thắng:** Đoán đúng tất cả các chữ cái trước khi hết lượt sai
   - **Thua:** Hết 5 lượt sai mà chưa hoàn thành từ

5. **Kết quả:**
   - Thời gian hoàn thành trò chơi được lưu lại
   - Số lượt sai còn lại được lưu lại
   - Tất cả kết quả được ghi trong file `game_results.txt`

## Danh sách từ (Word List)

Từ được chọn ngẫu nhiên từ danh sách sau:
- python
- apple
- river
- computer
- programming
- hangman
- game
- challenge

Bạn có thể thêm thêm từ bằng cách chỉnh sửa biến `WORD_LIST` trong code.

## Tệp kết quả (Results File)

Khi hoàn thành mỗi trò chơi, kết quả được lưu trong file `game_results.txt`:

```
Timestamp: 2026-04-24 15:30:45
Word: python
Status: WON
Time taken: 45.23 seconds
Remaining attempts: 3
--------------------------------------------------
```

## Tính năng (Features)

- 🎮 Giao diện thân thiện với người dùng
- ⏱️ Theo dõi thời gian chơi
- 📊 Lưu kết quả vào file
- 🔄 Có thể chơi lại nhiều lần
- ✨ Thông báo chi tiết cho mỗi lần đoán
- 🎯 Kiểm tra lỗi nhập liệu
