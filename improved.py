import tkinter as tk
from tkinter import ttk
import pyodbc
# ket noi sql server
def connect_to_database():
    connect = pyodbc.connect(
        "DRIVER={SQL Server};"
        "SERVER=LocalHost;"
        "DATABASE=QuanLySach;"
    )
    return connect

# -----------------------------
# can giua cua so
def center_window(win, w=700, h=500):
    ws = win.winfo_screenwidth()
    hs = win.winfo_screenheight()
    x = (ws // 2) - (w // 2)
    y = (hs // 2) - (h // 2)
    win.geometry(f'{w}x{h}+{x}+{y}')
    win.resizable(False, False)

# -----------------------------
# thiet lap giao dien
window = tk.Tk()
window.title("Quản Lý Sách")
center_window(window, 500, 400)

title = tk.Label(window, text="Quản Lý Sách", font=("Time New Roman", 24))
title.pack(pady=15)
        
        
    
   





loc_frame = tk.Frame(window)
loc_frame.pack(pady=5)
tk.Label(loc_frame, text="Tìm: ").grid(row=0, column=0)
entry_search = tk.Entry(loc_frame, width=35)
entry_search.grid(row=0, column=1, padx=4)




frame = tk.Frame(window)
frame.pack(fill="both", expand=True)
scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side="right", fill="y")
columns = ("MaSach", "TenSach", "TacGia", "TheLoai", "GiaTien")
tree = ttk.Treeview(
    frame, columns=columns, show="headings",
    yscrollcommand=scrollbar.set
)
tree.heading("MaSach", text="Mã Sách")
tree.column("MaSach", width=80)
tree.heading("TenSach", text="Tên Sách")
tree.column("TenSach", width=180)
tree.heading("TacGia", text="Tác Giả")
tree.column("TacGia", width=120)
tree.heading("TheLoai", text="Thể Loại")
tree.column("TheLoai", width=100)
tree.heading("GiaTien", text="Giá Tiền")
tree.column("GiaTien", width=80)




tree.pack(fill="both", expand=True)
scrollbar.config(command=tree.yview)


columns = ("MaSach", "TenSach", "DonGia")
tree = ttk.Treeview(frame, columns=columns, show="headings")
tree.heading("MaSach", text="Mã Sách")
tree.heading("TenSach", text="Tên Sách")
tree.heading("DonGia", text="Đơn Giá")
tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)



menu_bar = tk.Menu(window)
window.config(menu=menu_bar)
root_menu = tk.Menu(menu_bar, tearoff=0)



menu_bar.add_cascade(label="Hệ thống", menu=root_menu)



window.mainloop()