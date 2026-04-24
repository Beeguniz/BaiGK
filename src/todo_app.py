"""
Core module for Todo List Application
Handles all business logic related to todo tasks
"""

import os
from datetime import datetime
from typing import List


class TodoApp:
    """
    Main application class for managing todo tasks.
    
    Attributes:
        tasks (List[str]): List of todo tasks
        data_file (str): Path to the data file for persistence
    """
    
    def __init__(self, data_file: str = "data/todo_list.txt"):
        """
        Initialize the TodoApp.
        
        Args:
            data_file (str): Path to store todo list. Defaults to 'data/todo_list.txt'
        """
        self.tasks: List[str] = []
        self.data_file = data_file
        self._ensure_data_directory()
        self._load_tasks_from_file()
    
    def _ensure_data_directory(self) -> None:
        """Create data directory if it doesn't exist."""
        directory = os.path.dirname(self.data_file)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
    
    def _load_tasks_from_file(self) -> None:
        """Load tasks from the data file if it exists."""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    lines = f.readlines()
                    self.tasks = [line.strip() for line in lines if line.strip()]
            except Exception as e:
                print(f"Lỗi khi tải file: {e}")
                self.tasks = []
    
    def add_task(self, task: str) -> bool:
        """
        Add a new task to the list.
        
        Args:
            task (str): Description of the task
            
        Returns:
            bool: True if task was added successfully, False otherwise
        """
        if not task or not task.strip():
            print("❌ Lỗi: Công việc không được để trống!")
            return False
        
        cleaned_task = task.strip()
        self.tasks.append(cleaned_task)
        print(f"✓ Đã thêm: {cleaned_task}")
        return True
    
    def display_tasks(self) -> None:
        """Display all tasks with numbering."""
        if not self.tasks:
            print("\nDanh sách công việc trống!")
            return
        
        print("\n" + "="*50)
        print("DANH SÁCH CÔNG VIỆC CẦN LÀM")
        print("="*50)
        
        for index, task in enumerate(self.tasks, 1):
            print(f"{index}. {task}")
        
        print("="*50 + "\n")
    
    def remove_task(self, task_number: int) -> bool:
        """
        Remove a task by its number.
        
        Args:
            task_number (int): The position number of the task (1-indexed)
            
        Returns:
            bool: True if task was removed, False otherwise
        """
        if task_number < 1 or task_number > len(self.tasks):
            print(f"Lỗi: Số thứ tự không hợp lệ (1-{len(self.tasks)})")
            return False
        
        removed_task = self.tasks.pop(task_number - 1)
        print(f"✓ Đã xóa: {removed_task}")
        return True
    
    def clear_all_tasks(self) -> bool:
        """
        Clear all tasks with confirmation.
        
        Returns:
            bool: True if tasks were cleared, False otherwise
        """
        if not self.tasks:
            print("Danh sách đã trống!")
            return False
        
        response = input("⚠️  Bạn chắc chắn muốn xóa tất cả công việc? (yes/no): ")
        if response.lower() in ['yes', 'y', 'có']:
            self.tasks.clear()
            print("Đã xóa tất cả công việc!")
            return True
        
        print("Hủy bỏ thao tác")
        return False
    
    def save_to_file(self) -> bool:
        """
        Save all tasks to the data file.
        
        Returns:
            bool: True if save was successful, False otherwise
        """
        try:
            with open(self.data_file, 'w', encoding='utf-8') as f:
                for index, task in enumerate(self.tasks, 1):
                    f.write(f"{index}. {task}\n")
            
            print(f"✓ Đã lưu danh sách vào {self.data_file}")
            return True
        except Exception as e:
            print(f"Lỗi khi lưu file: {e}")
            return False
    
    def get_task_count(self) -> int:
        """Get the number of tasks."""
        return len(self.tasks)
