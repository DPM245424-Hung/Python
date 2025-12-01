import tkinter as tk
from tkinter import ttk
import pyodbc

# KẾT NỐI SQL SERVER
def connect_db():
    try:
        conn = pyodbc.connect(
            'DRIVER={SQL Server};'
            'SERVER=DESKTOP-TUT1I5S\MSSQLSERVER2022;'
            'DATABASE=QuanLySach;'
            'Trusted_Connection=yes;'
        )
        return conn
    except Exception as error:
        print("Lỗi kết nối:", error)
        return None

# -----------------------------
# LẤY DANH SÁCH THỂ LOẠI
# -----------------------------
def load_categories():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT MaTheLoai, TenTheLoai FROM TheLoai")

    categories = [("Tất cả","Tất cả")]  # mục mặc định
    for row in cursor.fetchall():
        categories.append((str(row[0]), row[1]))

    conn.close()
    return categories


# -----------------------------
# TẢI DANH SÁCH SÁCH
# -----------------------------
def load_books():
    conn = connect_db()
    if not conn:
        return
    search_text = entry_search.get().strip()
    selected_category = category_var.get()
    query = """
        SELECT S.MaSach, S.TenSach, TG.TenTacGia, TL.TenTheLoai, S.DonGia
        FROM Sach S
        JOIN TacGia TG ON S.MaTacGia = TG.MaTacGia
        JOIN TheLoai TL ON S.MaTheLoai = TL.MaTheLoai
        WHERE 1=1
    """
    params = []
    # Lọc theo tên sách
    if search_text != "":
        query += " AND S.TenSach LIKE ?"
        params.append("%" + search_text + "%")

    # Lọc theo thể loại
    if selected_category != "0":
        query += " AND S.MaTheLoai = ?"
        params.append(selected_category)

    cursor = conn.cursor()
    cursor.execute(query, params)

    # Xóa dữ liệu cũ
    for item in tree.get_children():
        tree.delete(item)

    # Thêm dữ liệu mới
    for row in cursor.fetchall():
        tree.insert("", tk.END, values=row)

    conn.close()


# CAN GIỮ CỬA SỔ
def center_window(win, w=700, h=500):
    ws = win.winfo_screenwidth()
    hs = win.winfo_screenheight()
    x = (ws // 2) - (w // 2)
    y = (hs // 2) - (h // 2)
    win.geometry(f'{w}x{h}+{x}+{y}')
# GIAO DIỆN TKINTER

window = tk.Tk()
window.title("QUẢN LÝ SÁCH")
center_window(window, 700, 500)
# Tiêu đề
title = tk.Label(window, text="Quản lý danh sách sách", font=("Time New Roman", 16))
title.pack(pady=15)

# THANH TÌM KIẾM + LỌC
loc_frame = tk.Frame(window)
loc_frame.pack(pady=5)

# Tìm kiếm
tk.Label(loc_frame, text="Tìm: ").grid(row=0, column=0)
entry_search = tk.Entry(loc_frame, width=40)
entry_search.grid(row=0, column=1, padx=5)

# Lọc thể loại
tk.Label(loc_frame, text="Thể loại: ").grid(row=0, column=2)

categories = load_categories()
category_var = tk.StringVar(value="0")

combo_category = ttk.Combobox(
    loc_frame,
    textvariable=category_var,
    values=[c[1] for c in categories],
    state="readonly",
    width=20
)
combo_category.grid(row=0, column=3, padx=5)

# Gán giá trị id thể loại khi chọn
def on_category_change(event):
    selected_index = combo_category.current()
    category_var.set(categories[selected_index][0])
    load_books()

combo_category.bind("<<ComboboxSelected>>", on_category_change)

# Nút tìm kiếm
btn_search = tk.Button(loc_frame, text="Tìm", width=10, command=load_books)
btn_search.grid(row=0, column=4, padx=10)


# =========================
# BẢNG HIỂN THỊ SÁCH
# =========================
frame = tk.Frame(window)
frame.pack(fill="both", expand=True)

scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

columns = ("MaSach", "TenSach", "TacGia", "TheLoai", "DonGia")
tree = ttk.Treeview(
    frame, columns=columns, show="headings",
    yscrollcommand=scrollbar.set
)

tree.heading("MaSach", text="Mã sách")
tree.heading("TenSach", text="Tên sách")
tree.heading("TacGia", text="Tác giả")
tree.heading("TheLoai", text="Thể loại")
tree.heading("DonGia", text="Đơn giá")

tree.column("MaSach", width=80)
tree.column("TenSach", width=260)
tree.column("TacGia", width=150)
tree.column("TheLoai", width=120)
tree.column("DonGia", width=100)

tree.pack(fill="both", expand=True)
scrollbar.config(command=tree.yview)

# Tải dữ liệu lúc khởi động
load_books()

window.mainloop()