import tkinter as tk
from tkinter import ttk

# -------------------------------------------------------
# CỬA SỔ CHÍNH
# -------------------------------------------------------
root = tk.Tk()
root.title("Quản Lý Sách")
root.geometry("1100x650")

main_frame = tk.Frame(root, bg="#f2f2f2")
main_frame.pack(fill="both", expand=True)

# -------------------------------------------------------
# HÀM XOÁ NỘI DUNG MAIN FRAME
# -------------------------------------------------------
def clear_main():
    for widget in main_frame.winfo_children():
        widget.destroy()

# -------------------------------------------------------
# 1️⃣ MÀN HÌNH DANH SÁCH
# -------------------------------------------------------
def screen_danh_sach():
    clear_main()

    # Thanh top control
    top = tk.Frame(main_frame, bg="#f2f2f2")
    top.pack(fill="x", pady=5)

    # --- TÌM KIẾM ---
    tk.Label(top, text="Tìm kiếm:", bg="#f2f2f2").pack(side="left", padx=5)
    entry_search = tk.Entry(top, width=30)
    entry_search.pack(side="left")

    tk.Button(top, text="Search", width=10).pack(side="left", padx=5)

    # --- LỌC THỂ LOẠI ---
    tk.Label(top, text="Lọc thể loại:", bg="#f2f2f2").pack(side="left", padx=10)
    cb_filter = ttk.Combobox(top, width=20, state="readonly")
    cb_filter.pack(side="left")
     cb_filter.bind("<<ComboboxSelected>>", lambda e:taidulieu_sach())

    # --- CÁC NÚT ---
    btn_frame = tk.Frame(main_frame, bg="#f2f2f2")
    btn_frame.pack(fill="x", pady=5)

    tk.Button(btn_frame, text="Thêm sách", width=15).pack(side="left", padx=10)
    tk.Button(btn_frame, text="Chỉnh sửa", width=15).pack(side="left", padx=10)
    tk.Button(btn_frame, text="Xóa sách", width=15).pack(side="left", padx=10)

    # --- BẢNG DANH SÁCH ---
    table_frame = tk.Frame(main_frame)
    table_frame.pack(fill="both", expand=True)

    columns = ("ma", "ten", "loai", "gia", "xem")
    tree = ttk.Treeview(table_frame, columns=columns, show="headings")

    tree.heading("ma", text="Mã sách")
    tree.heading("ten", text="Tên sách")
    tree.heading("loai", text="Thể loại")
    tree.heading("gia", text="Đơn giá")
    tree.heading("xem", text="Xem")

    tree.column("ma", width=120)
    tree.column("ten", width=350)
    tree.column("loai", width=150)
    tree.column("gia", width=120)
    tree.column("xem", width=80)

    tree.pack(fill="both", expand=True)

# -------------------------------------------------------
# 2️⃣ MÀN HÌNH BÁN SÁCH
# -------------------------------------------------------
def screen_ban_sach():
    clear_main()

    tk.Label(main_frame, text="🛒 BÁN SÁCH", font=("Arial", 20)).pack(pady=20)

    tk.Label(main_frame, text="Mã sách:").pack()
    tk.Entry(main_frame, width=25).pack(pady=5)

    tk.Label(main_frame, text="Số lượng:").pack()
    tk.Entry(main_frame, width=10).pack(pady=5)

    tk.Button(main_frame, text="Thêm vào giỏ", width=20).pack(pady=15)

    cart = ttk.Treeview(main_frame, columns=("ma", "ten", "sl", "gia"), show="headings")
    cart.heading("ma", text="Mã")
    cart.heading("ten", text="Tên")
    cart.heading("sl", text="SL")
    cart.heading("gia", text="Giá")
    cart.pack(fill="both", expand=True, pady=15)

    tk.Button(main_frame, text="Thanh toán", width=20).pack(pady=10)

# -------------------------------------------------------
# 3️⃣ MÀN HÌNH BÁO CÁO
# -------------------------------------------------------
def screen_bao_cao():
    clear_main()

    tk.Label(main_frame, text="📊 BÁO CÁO", font=("Arial", 20)).pack(pady=20)

    tk.Button(main_frame, text="Báo cáo doanh thu", width=25).pack(pady=10)
    tk.Button(main_frame, text="Báo cáo tồn kho", width=25).pack(pady=10)

# -------------------------------------------------------
# 4️⃣ MƯỢN SÁCH (tùy chọn)
# -------------------------------------------------------
def screen_muon_sach():
    clear_main()

    tk.Label(main_frame, text="📘 MƯỢN SÁCH", font=("Arial", 20)).pack(pady=20)

    tk.Label(main_frame, text="Nhập mã sách:").pack()
    tk.Entry(main_frame, width=25).pack(pady=5)

    tk.Button(main_frame, text="Mượn sách", width=20).pack(pady=15)

# -------------------------------------------------------
# MENU
# -------------------------------------------------------
menu_bar = tk.Menu(root)
root.config(menu=menu_bar)

m = tk.Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="Danh Sách", menu=m)
m.add_command(label="Hiển thị", command=screen_danh_sach)

m2 = tk.Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="Bán Sách", menu=m2)
m2.add_command(label="Mở", command=screen_ban_sach)

m3 = tk.Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="Báo Cáo", menu=m3)
m3.add_command(label="Xem báo cáo", command=screen_bao_cao)

m4 = tk.Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="Mượn Sách", menu=m4)
m4.add_command(label="Quản lý mượn", command=screen_muon_sach)

# Mặc định mở màn hình Danh Sách
screen_danh_sach()

root.mainloop()
