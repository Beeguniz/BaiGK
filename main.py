"""
Entry point for the Todo List Application
"""

import sys
import os

# Add src to path so we can import the package
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.todo_app import TodoApp


def display_menu() -> None:
    """Display the main menu options."""
    print("\n" + "="*50)
    print("ỨNG DỤNG DANH SÁCH CÔNG VIỆC (TODO LIST)")
    print("="*50)
    print("1. Thêm công việc mới")
    print("2. Xem danh sách công việc")
    print("3. Xóa một công việc")
    print("4. Xóa tất cả công việc")
    print("5. Lưu danh sách vào file")
    print("6. Thoát ứng dụng")
    print("="*50)


def main() -> None:
    """Main application loop."""
    app = TodoApp()
    
    print("\nChào mừng bạn đến với ứng dụng To-do List!")
    
    while True:
        display_menu()
        choice = input("Nhập lựa chọn (1-6): ").strip()
        
        if choice == "1":
            # Add new task
            task = input("\nNhập công việc cần làm: ").strip()
            app.add_task(task)
        
        elif choice == "2":
            # Display all tasks
            app.display_tasks()
        
        elif choice == "3":
            # Remove a task
            if app.get_task_count() == 0:
                print("Danh sách trống, không có công việc để xóa!")
            else:
                app.display_tasks()
                try:
                    task_num = int(input("Nhập số thứ tự của công việc cần xóa: ").strip())
                    app.remove_task(task_num)
                except ValueError:
                    print("Lỗi: Vui lòng nhập một số hợp lệ!")
        
        elif choice == "4":
            # Clear all tasks
            app.clear_all_tasks()
        
        elif choice == "5":
            # Save to file
            app.save_to_file()
        
        elif choice == "6":
            # Exit
            print("\nCảm ơn bạn đã sử dụng ứng dụng To-do List!")
            print("Chúc bạn một ngày làm việc hiệu quả!")
            break
        
        else:
            print("Lỗi: Vui lòng nhập lựa chọn hợp lệ (1-6)!")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nỨng dụng đã bị dừng bởi người dùng.")
    except Exception as e:
        print(f"\nLỗi không mong muốn: {e}")
        sys.exit(1)
