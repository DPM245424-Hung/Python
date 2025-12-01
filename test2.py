import tkinter as tk
from tkinter import ttk, messagebox
import pyodbc

# ---------------------------------------------------
# KẾT NỐI DATABASE SQL SERVER
# ---------------------------------------------------
def get_connection():
    try:
        return pyodbc.connect(
            "DRIVER={SQL Server};"
            "SERVER=DESKTOP-TUT1I5S\MSSQLSERVER2022;"
            "DATABASE=QuanLySach;"
        )
    except Exception as e:
        messagebox.showerror("Lỗi kết nối", str(e))
        return None

# ---------------------------------------------------
# LOAD THỂ LOẠI CHO COMBOBOX
# ---------------------------------------------------
def load_theloai():
    conn = get_connection()
    if not conn:
        return

    cursor = conn.cursor()
    try:
        cursor.execute("SELECT TenTheLoai FROM TheLoai")
        rows = cursor.fetchall()

        cb_filter['values'] = ["Tất cả"] + [r[0] for r in rows]
        cb_filter.current(0)

    except Exception as ex:
        messagebox.showerror("Lỗi", str(ex))

    conn.close()


# ---------------------------------------------------
# LOAD DANH SÁCH SÁCH (CÓ LỌC + SEARCH)
# ---------------------------------------------------
def load_sach():
    conn = get_connection()
    if not conn:
        return

    cursor = conn.cursor()

    search_text = txt_search.get()
    filter_loai = cb_filter.get()

    query = """
        SELECT S.MaSach, S.TenSach, T.TenTheLoai, S.DonGia
        FROM Sach S, TheLoai T
        WHERE S.MaTheLoai = T.MaTheLoai
    """
    params = []

    #tìm kiếm
    if search_text.strip() != "":
        if search_text.isdigit():
            query += " AND S.MaSach LIKE ?"
            params.append("%" + search_text + "%")
        else:
            query += " AND S.TenSach LIKE ?"
            params.append("%" + search_text + "%")

    #lọc thể loại
    if filter_loai != "Tất cả":
        query += " AND T.TenTheLoai = ?"
        params.append(filter_loai)

    try:
        cursor.execute(query, params)
        rows = cursor.fetchall()

        # Xóa dữ liệu cũ
        tree.delete(*tree.get_children())

        # Đổ dữ liệu
        for r in rows:
            clean_row = [col if not isinstance(col, tuple) else col[0] for col in r]
            tree.insert("", "end", values=clean_row + ["[...]"])
    except Exception as ex:
        messagebox.showerror("Lỗi", str(ex))

    conn.close()


# ---------------------------------------------------
# HÀM THÊM SÁCH
# ---------------------------------------------------
def add_sach():
    win = tk.Toplevel(root)
    win.title("Thêm sách")
    win.geometry("350x300")

    # ======= UI Thêm =======
    tk.Label(win, text="Mã sách:").pack()
    e_ma = tk.Entry(win, width=30)
    e_ma.pack()

    tk.Label(win, text="Tên sách:").pack()
    e_ten = tk.Entry(win,width=30)
    e_ten.pack()

    tk.Label(win, text="Mã tác giả:").pack()
    e_tg = tk.Entry(win,width=30)
    e_tg.pack()

    tk.Label(win, text="Mã thể loại:").pack()
    e_tl = tk.Entry(win,width=30)
    e_tl.pack()

    tk.Label(win, text="Mã NXB:").pack()
    e_nxb = tk.Entry(win,width=30)
    e_nxb.pack()

    tk.Label(win, text="Đơn giá:").pack()
    e_dg = tk.Entry(win,width=30)
    e_dg.pack()
    def add_book(): # Lưu sách vào database
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
            """
                INSERT INTO Sach (MaSach, TenSach, MaTacGia, MaTheLoai, MaNXB, DonGia)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (e_ma.get(), e_ten.get(), e_tg.get(), e_tl.get(), e_nxb.get(), e_dg.get()))
            conn.commit()
            messagebox.showinfo("Đã thêm sách")
            win.destroy()
            load_sach()
    tk.Button(win, text="Thêm", command=add_book).pack(pady=10)



# ---------------------------------------------------
# HÀM XÓA SÁCH
# ---------------------------------------------------
def delete_sach():
    win = tk.Toplevel(root)
    win.title("Xoá sách")
    win.geometry("300x150")

    tk.Label(win, text="Nhập mã sách cần xoá:").pack()
    e_ma = tk.Entry(win)
    e_ma.pack()

    def delete_book():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM Sach WHERE MaSach = ?", (e_ma.get(),))
        conn.commit()
        messagebox.showinfo("Thành công", "Đã xoá sách")
        win.destroy()
        load_sach()

    tk.Button(win, text="Xoá", command=delete_book).pack(pady=10)


# ---------------------------------------------------
# HÀM CHỈNH SỬA SÁCH
# ---------------------------------------------------
def edit_sach():
    win = tk.Toplevel(root)
    win.title("Chỉnh sửa sách")
    win.geometry("350x320")

    # ======= INPUT MÃ SÁCH =======
    tk.Label(win, text="Nhập mã sách cần sửa:").pack()
    e_find = tk.Entry(win)
    e_find.pack()

    # ======= FIELDS =======
    tk.Label(win, text="Tên sách:").pack()
    e_ten = tk.Entry(win)
    e_ten.pack()

    tk.Label(win, text="Mã tác giả:").pack()
    e_tg = tk.Entry(win)
    e_tg.pack()

    tk.Label(win, text="Mã thể loại:").pack()
    e_tl = tk.Entry(win)
    e_tl.pack()

    tk.Label(win, text="Mã NXB:").pack()
    e_nxb = tk.Entry(win)
    e_nxb.pack()

    tk.Label(win, text="Đơn giá:").pack()
    e_dg = tk.Entry(win)
    e_dg.pack()

    # ======= NÚT TẢI DỮ LIỆU =======
    def load_book():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT TenSach, MaTacGia, MaTheLoai, MaNXB, DonGia
            FROM Sach
            WHERE MaSach = ?""", (e_find.get(),))
        row = cursor.fetchone()

        if not row:
            messagebox.showerror("Lỗi", "Không tìm thấy sách")
            return

        e_ten.delete(0, tk.END)
        e_ten.insert(0, row[0])

        e_tg.delete(0, tk.END)
        e_tg.insert(0, row[1])

        e_tl.delete(0, tk.END)
        e_tl.insert(0, row[2])

        e_nxb.delete(0, tk.END)
        e_nxb.insert(0, row[3])

        e_dg.delete(0, tk.END)
        e_dg.insert(0, row[4])

    tk.Button(win, text="Tải dữ liệu", command=load_book).pack(pady=5)

    # ======= NÚT LƯU =======
    def update_book():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE Sach
            SET TenSach = ?, MaTacGia = ?, MaTheLoai = ?, MaNXB = ?, DonGia = ?
            WHERE MaSach = ?
        """, (e_ten.get(), e_tg.get(), e_tl.get(), e_nxb.get(), e_dg.get(), e_find.get()))
        conn.commit()
        messagebox.showinfo("Thành công", "Đã cập nhật sách")
        win.destroy()
        load_sach()
    tk.Button(win, text="Lưu thay đổi", command=update_book).pack(pady=10)

def on_tree_click(event):
    region = tree.identify("region", event.x, event.y)
    if region != "cell":
        return

    col = tree.identify_column(event.x)
    row = tree.identify_row(event.y)

    # Nếu click vào cột "Xem"
    if col == "#5":  # vì Xem là cột thứ 5
        selected = tree.item(row, "values")
        if selected:
            ma_sach = selected[0]
            open_detail_window(ma_sach)


def open_detail_window(ma_sach):
    win = tk.Toplevel(root)
    win.title("Thông tin chi tiết sách")
    win.geometry("400x300")
    cursor = get_connection().cursor()
    cursor.execute("""
        SELECT s.MaSach, s.TenSach, tg.TenTacGia, tl.TenTheLoai, nxb.TenNXB, s.DonGia, cts.SoLuong
        FROM Sach s, TacGia tg, TheLoai tl, NhaXuatBan nxb, ChiTietDonHang cts
        WHERE s.MaTacGia = tg.MaTacGia AND s.MaTheLoai = tl.MaTheLoai AND s.MaNXB = nxb.MaNXB AND s.MaSach = cts.MaSach
        AND s.MaSach = ?
    """, (ma_sach,))

    row = cursor.fetchone()

    if not row:
        messagebox.showerror("Lỗi", "Không tìm thấy thông tin sách")
        win.destroy()
        return

    labels = [
        "Mã sách: " + str(row[0]),
        "Tên sách: " + str(row[1]),
        "Tác giả: " + str(row[2]),
        "Thể loại: " + str(row[3]),
        "Nhà xuất bản: " + str(row[4]),
        "Đơn giá: " + str(row[5]),
        "Số Lượng: " + str(row[6]),
    ]
    for text in labels:
        tk.Label(win, text=text, anchor="w").pack(fill="x", padx=10, pady=3)




def open_sell_window():
    sell_win = tk.Toplevel(root)
    sell_win.title("Bán Sách")
    sell_win.geometry("600x450")

    # =============== FRAME TÌM SÁCH ===============
    frame_search = tk.LabelFrame(sell_win, text="Tìm sách")
    frame_search.pack(fill="x", padx=10, pady=5)

    tk.Label(frame_search, text="Tên sách:").grid(row=0, column=0, padx=5, pady=5)
    e_search = tk.Entry(frame_search, width=30)
    e_search.grid(row=0, column=1, padx=5)

    def search_book():
        for row in book_tree.get_children():
            book_tree.delete(row)
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT MaSach, TenSach, DonGia
            FROM Sach
            WHERE TenSach LIKE N'%{}%'
        """.format(e_search.get()))

        rows = cursor.fetchall()

        for row in rows:
            clean = [col if not isinstance(col, tuple) else col[0] for col in row]
            book_tree.insert("", "end", values=clean)

    tk.Button(frame_search, text="Tìm", command=search_book).grid(row=0, column=2, padx=5)

    # =============== DANH SÁCH SÁCH ===============
    frame_list = tk.LabelFrame(sell_win, text="Danh sách sách")
    frame_list.pack(fill="both", expand=True, padx=10, pady=5)

    book_tree = ttk.Treeview(frame_list, columns=("MaSach", "TenSach", "DonGia"), show="headings")
    book_tree.heading("MaSach", text="Mã sách")
    book_tree.heading("TenSach", text="Tên sách")
    book_tree.heading("DonGia", text="Đơn giá")
    book_tree.column("DonGia", width=80)
    book_tree.pack(fill="both", expand=True)

    # =============== GIỎ HÀNG ===============
    cart_frame = tk.LabelFrame(sell_win, text="Giỏ hàng")
    cart_frame.pack(fill="both", expand=True, padx=10, pady=5)

    cart_tree = ttk.Treeview(cart_frame, columns=("MaSach", "TenSach", "SoLuong", "ThanhTien"),
                             show="headings")
    cart_tree.heading("MaSach", text="Mã sách")
    cart_tree.heading("TenSach", text="Tên sách")
    cart_tree.heading("SoLuong", text="Số lượng")
    cart_tree.heading("ThanhTien", text="Thành tiền")
    cart_tree.column("SoLuong", width=70)
    cart_tree.column("ThanhTien", width=100)
    cart_tree.pack(fill="both", expand=True)

    # =============== CHỨC NĂNG GIỎ HÀNG ===============
    frame_action = tk.Frame(sell_win)
    frame_action.pack(fill="x", padx=10, pady=5)

    tk.Label(frame_action, text="Số lượng:").pack(side="left")
    e_qty = tk.Entry(frame_action, width=5)
    e_qty.pack(side="left", padx=5)
    e_qty.insert(0, "1")

    # ----- Thêm vào giỏ -----
    def add_to_cart():
        selected = book_tree.focus()
        if not selected:
            messagebox.showwarning("Lỗi", "Hãy chọn sách.")
            return

        ma, ten, gia = book_tree.item(selected, "values")
        qty = int(e_qty.get())
        thanh_tien = qty * float(gia)

        cart_tree.insert("", "end", values=(ma, ten, qty, thanh_tien))

    tk.Button(frame_action, text="Thêm vào giỏ", command=add_to_cart).pack(side="left", padx=5)

    # ----- Xoá khỏi giỏ -----
    def remove_from_cart():
        selected = cart_tree.focus()
        if selected:
            cart_tree.delete(selected)

    tk.Button(frame_action, text="Xoá khỏi giỏ", command=remove_from_cart).pack(side="left", padx=5)

    # =============== THANH TOÁN ===============
    def checkout():
        if not cart_tree.get_children():
            messagebox.showerror("Lỗi", "Giỏ hàng trống.")
            return
        conn = get_connection()
        # Tạo mã hoá đơn mới
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM DonHang")
        count = cursor.fetchone()[0] + 1
        ma_dh = f"DH{count:03d}"

        tong_tien = 0
        items = []

        # Lấy dữ liệu giỏ hàng
        for item in cart_tree.get_children():
            ma, ten, so_luong, tien = cart_tree.item(item, "values")
            tong_tien += float(tien)
            items.append((ma, so_luong, tien))

        # INSERT Đơn Hàng
        cursor.execute("""
            INSERT INTO DonHang (MaDonHang, NgayLap, TenKhachHang, TongTien)
            VALUES (?, GETDATE(), N'Khách Lẻ', ?)
        """, (ma_dh, tong_tien))

        # INSERT Chi tiết đơn hàng
        for ma_sach, so_luong, don_gia in items:
            cursor.execute("""
                INSERT INTO ChiTietDonHang (MaDonHang, MaSach, SoLuong, DonGia)
                VALUES (?, ?, ?, ?)
            """, (ma_dh, ma_sach, so_luong, don_gia))

        conn.commit()
        messagebox.showinfo("Thành công", f"Đã thanh toán hoá đơn {ma_dh}")
        sell_win.destroy()

    tk.Button(sell_win, text="Thanh toán", bg="#2ecc71", fg="white",
              command=checkout).pack(pady=10)
# ---------------------------------------------------
# GIAO DIỆN CHÍNH
# ---------------------------------------------------
root = tk.Tk()
root.title("Quản Lý Sách")

def center_window(win, w=700, h=500):
    ws = win.winfo_screenwidth()
    hs = win.winfo_screenheight()
    x = (ws // 2) - (w // 2)
    y = (hs // 2) - (h // 2)
    win.geometry(f'{w}x{h}+{x}+{y}')
    win.resizable(True, True)
center_window(root)



# ========= MENU ==========
menu_bar = tk.Menu(root)
menu_list = tk.Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="Danh sách", menu=menu_list)
root.config(menu=menu_bar)

menu_bar.add_command(label="Bán Sách", command=open_sell_window)
root.config(menu=menu_bar)


# ========= THANH TÌM KIẾM + LỌC ==========
frame_top = tk.Frame(root)
frame_top.pack(fill=tk.X, padx=10, pady=5)

tk.Label(frame_top, text="Tìm kiếm:").pack(side=tk.LEFT)
txt_search = tk.Entry(frame_top, width=30)
txt_search.pack(side=tk.LEFT, padx=5)

btn_search = tk.Button(frame_top, text="Search", command=load_sach)
btn_search.pack(side=tk.LEFT, padx=5)

tk.Label(frame_top, text="Lọc thể loại:").pack(side=tk.LEFT, padx=20)
cb_filter = ttk.Combobox(frame_top, width=20, state="readonly")
cb_filter.pack(side=tk.LEFT)
cb_filter.bind("<<ComboboxSelected>>", lambda e: load_sach())


# ========= THANH NÚT CHỨC NĂNG (Thêm - Xóa - Sửa) ==========
frame_buttons = tk.Frame(root)
frame_buttons.pack(fill=tk.X, padx=10, pady=5)

btn_add = tk.Button(frame_buttons, text="Thêm sách", width=12, command=add_sach)
btn_add.pack(side=tk.LEFT, padx=5)

btn_edit = tk.Button(frame_buttons, text="Chỉnh sửa", width=12, command=edit_sach)
btn_edit.pack(side=tk.LEFT, padx=5)

btn_delete = tk.Button(frame_buttons, text="Xóa sách", width=12, command=delete_sach)
btn_delete.pack(side=tk.LEFT, padx=5)


# ========= BẢNG DANH SÁCH SÁCH ==========
columns = ("MaSach", "TenSach", "TheLoai", "DonGia", "Xem")

tree = ttk.Treeview(root, columns=columns, show="headings")
tree.heading("MaSach", text="Mã sách")
tree.heading("TenSach", text="Tên sách")
tree.heading("TheLoai", text="Thể loại")
tree.heading("DonGia", text="Đơn giá")
tree.pack(fill=tk.BOTH, expand=True, padx=0, pady=0)

# Cấu hình cột "Xem"
tree.heading("Xem", text="Xem")
tree.column("Xem", width=50, anchor="center")
tree.bind("<Button-1>", on_tree_click)

# KHỞI TẠO DỮ LIỆU COMBOBOX + LOAD SÁCH
load_theloai()
load_sach()

root.mainloop()