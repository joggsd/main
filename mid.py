import tkinter as tk
from tkinter import scrolledtext, filedialog, messagebox
import os

class Notepad:
    """
    Tkinter를 사용한 기본 메모장 애플리케이션 클래스.
    파일 열기, 저장, 새 파일 생성 및 기본 편집 기능을 포함합니다.
    """
    def __init__(self, root):
        self.root = root
        self.root.title("메모장")
        self.root.geometry("600x400")

        # 현재 열려있는 파일 경로를 저장하기 위한 변수
        self.current_file_path = None
        self._is_content_modified = False

        # 스크롤 가능한 텍스트 위젯 생성 (undo 기능 활성화)
        self.text_area = scrolledtext.ScrolledText(self.root, wrap=tk.WORD, undo=True)
        self.text_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        self.text_area.bind("<<Modified>>", self._on_content_modified)

        # 메뉴바 생성
        self._create_menu()

        # 초기 텍스트 삽입
        self.text_area.insert(tk.INSERT, "메모장을 만들어봐요")
        self.text_area.edit_modified(False) # 초기 텍스트는 수정된 것으로 간주하지 않음

        # 창 닫기 버튼(X) 클릭 시 이벤트 처리
        self.root.protocol("WM_DELETE_WINDOW", self.exit_app)

    def _create_menu(self):
        """메뉴바와 파일, 편집 메뉴를 생성합니다."""
        menubar = tk.Menu(self.root)
        
        # 파일 메뉴
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="새 파일", command=self.new_file, accelerator="Ctrl+N")
        file_menu.add_command(label="열기", command=self.open_file, accelerator="Ctrl+O")
        file_menu.add_command(label="저장", command=self.save_file, accelerator="Ctrl+S")
        file_menu.add_command(label="다른 이름으로 저장", command=self.save_as_file, accelerator="Ctrl+Shift+S")
        file_menu.add_separator()
        file_menu.add_command(label="끝내기", command=self.exit_app)
        menubar.add_cascade(label="파일", menu=file_menu)
        
        # 편집 메뉴
        edit_menu = tk.Menu(menubar, tearoff=0)
        edit_menu.add_command(label="실행 취소", command=self.text_area.edit_undo, accelerator="Ctrl+Z")
        edit_menu.add_command(label="다시 실행", command=self.text_area.edit_redo, accelerator="Ctrl+Y")
        edit_menu.add_separator()
        edit_menu.add_command(label="잘라내기", command=self._cut_text, accelerator="Ctrl+X")
        edit_menu.add_command(label="복사", command=self._copy_text, accelerator="Ctrl+C")
        edit_menu.add_command(label="붙여넣기", command=self._paste_text, accelerator="Ctrl+V")
        edit_menu.add_separator()
        edit_menu.add_command(label="모두 선택", command=self._select_all, accelerator="Ctrl+A")
        menubar.add_cascade(label="편집", menu=edit_menu)

        self.root.config(menu=menubar)

        # 단축키 바인딩
        self.root.bind("<Control-n>", lambda event: self.new_file())
        self.root.bind("<Control-o>", lambda event: self.open_file())
        self.root.bind("<Control-s>", lambda event: self.save_file())
        self.root.bind("<Control-S>", lambda event: self.save_as_file()) # Ctrl+Shift+S
        self.root.bind("<Control-a>", lambda event: self._select_all())

    def _on_content_modified(self, event=None):
        """텍스트 위젯 내용이 수정될 때 호출됩니다."""
        self._is_content_modified = self.text_area.edit_modified()
        title = self.root.title()
        if self._is_content_modified and not title.startswith("*"):
            self.root.title(f"*{title}")
        elif not self._is_content_modified and title.startswith("*"):
            self.root.title(title[1:])

    def _prompt_save_if_needed(self):
        """내용이 수정되었으면 저장 여부를 묻습니다."""
        if not self._is_content_modified:
            return True # 계속 진행
        
        result = messagebox.askyesnocancel("메모장", "변경 내용을 저장하시겠습니까?")
        if result is True: # '예'
            self.save_file()
            return not self._is_content_modified # 저장 실패 시 False 반환
        elif result is False: # '아니오'
            return True
        else: # '취소'
            return False

    def new_file(self):
        """텍스트 영역을 비우고 새 파일 상태로 만듭니다."""
        if not self._prompt_save_if_needed():
            return
        self.text_area.delete(1.0, tk.END)
        self.current_file_path = None
        self.root.title("메모장 - 새 파일")
        self.text_area.edit_modified(False)

    def open_file(self):
        """파일을 열어 텍스트 영역에 표시합니다."""
        if not self._prompt_save_if_needed():
            return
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
            self.root.title(f"{os.path.basename(file_path)} - 메모장")
            self.text_area.edit_modified(False)
        except Exception as e:
            messagebox.showerror("오류", f"파일을 여는 중 오류가 발생했습니다: {e}")

    def save_file(self):
        """현재 파일을 저장합니다. 새 파일인 경우 '다른 이름으로 저장'을 호출합니다."""
        if self.current_file_path:
            try:
                with open(self.current_file_path, "w", encoding="utf-8") as file:
                    file.write(self.text_area.get("1.0", "end-1c"))
                self.text_area.edit_modified(False)
                return True
            except Exception as e:
                messagebox.showerror("오류", f"파일을 저장하는 중 오류가 발생했습니다: {e}")
                return False
        else:
            return self.save_as_file()

    def save_as_file(self):
        """새로운 파일로 저장합니다."""
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        if not file_path:
            return False
            
        try:
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(self.text_area.get("1.0", "end-1c"))
            self.current_file_path = file_path
            self.root.title(f"{os.path.basename(file_path)} - 메모장")
            self.text_area.edit_modified(False)
            return True
        except Exception as e:
            messagebox.showerror("오류", f"파일을 저장하는 중 오류가 발생했습니다: {e}")
            return False

    def _cut_text(self):
        self.text_area.event_generate("<<Cut>>")
        return "break"

    def _copy_text(self):
        self.text_area.event_generate("<<Copy>>")
        return "break"

    def _paste_text(self):
        self.text_area.event_generate("<<Paste>>")
        return "break"

    def _select_all(self, event=None):
        self.text_area.tag_add(tk.SEL, "1.0", tk.END)
        self.text_area.mark_set(tk.INSERT, "1.0")
        self.text_area.see(tk.INSERT)
        return 'break'

    def exit_app(self):
        """애플리케이션을 종료합니다."""
        if self._prompt_save_if_needed():
            self.root.destroy()

if __name__ == "__main__":
    window = tk.Tk()
    app = Notepad(window)
    window.mainloop()
