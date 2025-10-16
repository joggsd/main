import tkinter as tk
from tkinter import scrolledtext, filedialog, messagebox

class Notepad:
    """
    Tkinter를 사용한 기본 메모장 애플리케이션 클래스.
    파일 열기, 저장, 새 파일 생성 등의 기능을 포함합니다.
    """
    def __init__(self, root):
        self.root = root
        self.root.title("메모장")
        self.root.geometry("600x400")

        # 현재 열려있는 파일 경로를 저장하기 위한 변수
        self.current_file_path = None

        # 스크롤 가능한 텍스트 위젯 생성
        self.text_area = scrolledtext.ScrolledText(self.root, wrap=tk.WORD)
        self.text_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        # 메뉴바 생성
        self._create_menu()

        # 초기 텍스트 삽입
        self.text_area.insert(tk.INSERT, "메모장을 만들어봐요")

    def _create_menu(self):
        """메뉴바와 파일 메뉴를 생성합니다."""
        menubar = tk.Menu(self.root)
        
        # 파일 메뉴
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="새 파일", command=self.new_file)
        file_menu.add_command(label="열기", command=self.open_file)
        file_menu.add_command(label="저장", command=self.save_file)
        file_menu.add_command(label="다른 이름으로 저장", command=self.save_as_file)
        file_menu.add_separator()
        file_menu.add_command(label="끝내기", command=self.exit_app)
        
        menubar.add_cascade(label="파일", menu=file_menu)
        
        self.root.config(menu=menubar)

    def new_file(self):
        """텍스트 영역을 비우고 새 파일 상태로 만듭니다."""
        self.text_area.delete(1.0, tk.END)
        self.current_file_path = None
        self.root.title("메모장 - 새 파일")

    def open_file(self):
        """파일을 열어 텍스트 영역에 표시합니다."""
        file_path = filedialog.askopenfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        if not file_path:
            return
        
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                self.text_area.delete(1.0, tk.END)
                self.text_area.insert(tk.INSERT, file.read())
            self.current_file_path = file_path
            self.root.title(f"메모장 - {file_path}")
        except Exception as e:
            messagebox.showerror("오류", f"파일을 여는 중 오류가 발생했습니다: {e}")

    def save_file(self):
        """현재 파일을 저장합니다. 새 파일인 경우 '다른 이름으로 저장'을 호출합니다."""
        if self.current_file_path:
            try:
                with open(self.current_file_path, "w", encoding="utf-8") as file:
                    file.write(self.text_area.get(1.0, tk.END))
                self.root.title(f"메모장 - {self.current_file_path}")
            except Exception as e:
                messagebox.showerror("오류", f"파일을 저장하는 중 오류가 발생했습니다: {e}")
        else:
            self.save_as_file()

    def save_as_file(self):
        """새로운 파일로 저장합니다."""
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        if not file_path:
            return
            
        try:
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(self.text_area.get(1.0, tk.END))
            self.current_file_path = file_path
            self.root.title(f"메모장 - {file_path}")
        except Exception as e:
            messagebox.showerror("오류", f"파일을 저장하는 중 오류가 발생했습니다: {e}")

    def exit_app(self):
        """애플리케이션을 종료합니다."""
        self.root.destroy()

if __name__ == "__main__":
    window = tk.Tk()
    app = Notepad(window)
    window.mainloop()
