import tkinter as tk
from tkinter import scrolledtext

# 1. 메인 윈도우(기본 창) 생성
window = tk.Tk()

# 2. 윈도우 제목 설정
window.title("메모장")

# 3. 윈도우 초기 크기 설정
window.geometry("600x400")

# 4. 스크롤 가능한 텍스트 입력 공간 생성
#    - wrap=tk.WORD: 단어 단위로 자동 줄바꿈을 해줍니다.
text_area = scrolledtext.ScrolledText(window, wrap=tk.WORD)

# 5. 텍스트 입력 공간을 윈도우에 배치
#    - fill=tk.BOTH, expand=True: 창 크기가 변경될 때 텍스트 공간도 함께 조절됩니다.
text_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# 6. 텍스트 영역에 초기 텍스트 추가
text_area.insert(tk.INSERT, "메모장을 만들어봐요")

# 7. 윈도우가 화면에 계속 표시되도록 실행
window.mainloop()

