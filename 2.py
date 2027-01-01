import tkinter as tk
from tkinter import messagebox
import random

class Minesweeper:
    def __init__(self, root, rows=9, cols=9, mines=10):
        self.root = root
        self.root.title("Python 扫雷")
        self.rows = rows
        self.cols = cols
        self.mines = mines
        self.buttons = []
        self.board = []
        self.game_over = False
        self.flags = 0

        self.reset()

    def reset(self):
        self.game_over = False
        self.flags = 0
        self.board = [[0]*self.cols for _ in range(self.rows)]
        self.revealed = [[False]*self.cols for _ in range(self.rows)]
        self.flagged = [[False]*self.cols for _ in range(self.rows)]

        # 放雷
        mines_placed = 0
        while mines_placed < self.mines:
            r = random.randrange(self.rows)
            c = random.randrange(self.cols)
            if self.board[r][c] != -1:
                self.board[r][c] = -1
                mines_placed += 1

        # 计算数字
        for r in range(self.rows):
            for c in range(self.cols):
                if self.board[r][c] == -1:
                    continue
                count = 0
                for dr in (-1,0,1):
                    for dc in (-1,0,1):
                        if dr == 0 and dc == 0: continue
                        nr, nc = r+dr, c+dc
                        if 0 <= nr < self.rows and 0 <= nc < self.cols:
                            if self.board[nr][nc] == -1:
                                count += 1
                self.board[r][c] = count

        # 重新生成按钮
        for widget in self.root.winfo_children():
            if isinstance(widget, tk.Frame):
                widget.destroy()

        frame = tk.Frame(self.root)
        frame.pack()

        self.buttons = []
        for r in range(self.rows):
            row_btns = []
            for c in range(self.cols):
                btn = tk.Button(frame, width=3, height=1,
                                command=lambda r=r, c=c: self.click(r, c))
                btn.bind("<Button-3>", lambda e, r=r, c=c: self.right_click(r, c))
                btn.grid(row=r, column=c)
                row_btns.append(btn)
            self.buttons.append(row_btns)

    def click(self, r, c):
        if self.game_over or self.revealed[r][c] or self.flagged[r][c]:
            return
        if self.board[r][c] == -1:
            self.buttons[r][c].config(text="💣", bg="red")
            self.game_over = True
            messagebox.showinfo("游戏结束", "你踩到地雷了！")
            return
        self.reveal(r, c)
        self.check_win()

    def reveal(self, r, c):
        if self.revealed[r][c] or self.flagged[r][c]:
            return
        self.revealed[r][c] = True
        btn = self.buttons[r][c]
        btn.config(relief=tk.SUNKEN, state=tk.DISABLED)
        val = self.board[r][c]
        if val > 0:
            btn.config(text=str(val))
        else:
            for dr in (-1,0,1):
                for dc in (-1,0,1):
                    if dr == 0 and dc == 0: continue
                    nr, nc = r+dr, c+dc
                    if 0 <= nr < self.rows and 0 <= nc < self.cols:
                        self.reveal(nr, nc)

    def right_click(self, r, c):
        if self.game_over or self.revealed[r][c]:
            return
        self.flagged[r][c] = not self.flagged[r][c]
        if self.flagged[r][c]:
            self.buttons[r][c].config(text="⚑", bg="yellow")
        else:
            self.buttons[r][c].config(text="", bg="SystemButtonFace")

    def check_win(self):
        for r in range(self.rows):
            for c in range(self.cols):
                if self.board[r][c] != -1 and not self.revealed[r][c]:
                    return
        self.game_over = True
        messagebox.showinfo("恭喜", "你赢了！")

if __name__ == "__main__":
    root = tk.Tk()
    game = Minesweeper(root)
    tk.Button(root, text="重新开始", command=game.reset).pack(pady=5)
    root.mainloop()