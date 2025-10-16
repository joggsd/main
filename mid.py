import tkinter as tk
from tkinter import scrolledtext

# 메인 윈도우 생성
window = tk.Tk()

# 윈도우 제목 설정
window.title("메모장")

# 윈도우 초기 크기 설정
window.geometry("600x400")

# 스크롤 가능한 텍스트 위젯 생성
# wrap=tk.WORD는 단어 단위로 자동 줄바꿈을 해줍니다.
text_area = scrolledtext.ScrolledText(window, wrap=tk.WORD)

# 텍스트 위젯을 윈도우에 배치하고, 윈도우 크기 변경 시 함께 조절되도록 설정
text_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# 텍스트 영역에 초기 텍스트 추가
text_area.insert(tk.INSERT, "메모장을 만들어봐요")

# 윈도우가 화면에 표시되고 사용자 입력을 받을 수 있도록 대기
window.mainloop()
