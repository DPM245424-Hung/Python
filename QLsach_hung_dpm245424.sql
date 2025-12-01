
CREATE DATABASE IF NOT EXISTS QLSach CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE QLSach;


CREATE TABLE TacGia (
    MaTacGia VARCHAR(10) NOT NULL PRIMARY KEY,
    TenTacGia VARCHAR(50) NOT NULL
);


CREATE TABLE TheLoai (
    MaTheLoai VARCHAR(10) NOT NULL PRIMARY KEY,
    TenTheLoai VARCHAR(50) NOT NULL
);

-- 4. Tạo bảng NhaXuatBan
CREATE TABLE NhaXuatBan (
    MaNXB VARCHAR(10) NOT NULL PRIMARY KEY,
    TenNXB VARCHAR(50) NOT NULL
);


CREATE TABLE Sach (
    MaSach VARCHAR(15) NOT NULL PRIMARY KEY,
    TenSach VARCHAR(150) NOT NULL,
    MaTacGia VARCHAR(10) NOT NULL,
    MaTheLoai VARCHAR(10) NOT NULL,
    MaNXB VARCHAR(10) NOT NULL,
    Soluongton INT NOT NULL DEFAULT 0,
    DonGia DECIMAL(10,2) DEFAULT 0,
    FOREIGN KEY (MaTacGia) REFERENCES TacGia(MaTacGia),
    FOREIGN KEY (MaTheLoai) REFERENCES TheLoai(MaTheLoai),
    FOREIGN KEY (MaNXB) REFERENCES NhaXuatBan(MaNXB)
);


CREATE TABLE DonHang (
    MaDonHang VARCHAR(10) PRIMARY KEY NOT NULL,
    NgayLap DATE,
    TenKhachHang VARCHAR(100),
    TongTien DECIMAL(10,2) DEFAULT 0
);

-- 7. Tạo bảng ChiTietDonHang
CREATE TABLE ChiTietDonHang (
    MaDonHang VARCHAR(10) NOT NULL,
    MaSach VARCHAR(15) NOT NULL,
    SoLuong INT NOT NULL DEFAULT 0,
    DonGia DECIMAL(10,2) DEFAULT 0,
    PRIMARY KEY (MaDonHang, MaSach),
    FOREIGN KEY (MaDonHang) REFERENCES DonHang(MaDonHang),
    FOREIGN KEY (MaSach) REFERENCES Sach(MaSach)
);





INSERT INTO TacGia (MaTacGia, TenTacGia) VALUES
('TG001', 'Nguyễn Nhật Ánh'),
('TG002', 'Haruki Murakami'),
('TG003', 'J.K. Rowling'),
('TG004', 'Tô Hoài'),
('TG005', 'Ngô Tất Tố');

INSERT INTO TheLoai (MaTheLoai, TenTheLoai) VALUES
('TL01', 'Tiểu thuyết'),
('TL02', 'Khoa học viễn tưởng'),
('TL03', 'Truyện thiếu nhi'),
('TL04', 'Sách giáo khoa'),
('TL05', 'Trinh thám');

INSERT INTO NhaXuatBan (MaNXB, TenNXB) VALUES
('NXB01', 'NXB Trẻ'),
('NXB02', 'NXB Kim Đồng'),
('NXB03', 'NXB Giáo dục'),
('NXB04', 'NXB Văn học');

INSERT INTO Sach (MaSach, TenSach, MaTacGia, MaTheLoai, MaNXB, Soluongton, DonGia) VALUES
('S0005', 'Truyện Kiều', 'TG004', 'TL01', 'NXB04', 70, 110000.00),
('S0006', 'Dế Mèn Phiêu Lưu Ký', 'TG004', 'TL03', 'NXB02', 85, 75000.00),
('S0007', 'Tắt Đèn', 'TG005', 'TL01', 'NXB04', 50, 90000.00),
('S0008', 'Hình học 12', 'TG001', 'TL04', 'NXB03', 100, 50000.00); 

INSERT INTO Sach (MaSach, TenSach, MaTacGia, MaTheLoai, MaNXB, Soluongton, DonGia) VALUES
('S0001', 'Mắt Biếc', 'TG001', 'TL01', 'NXB01', 45, 95000.00),
('S0002', 'Rừng Na Uy', 'TG002', 'TL01', 'NXB01', 30, 120000.00),
('S0003', 'Harry Potter và Hòn Đá Phù Thủy', 'TG003', 'TL03', 'NXB02', 60, 150000.00),
('S0004', 'Cho tôi xin một vé đi tuổi thơ', 'TG001', 'TL03', 'NXB01', 55, 80000.00);

INSERT INTO DonHang (MaDonHang, NgayLap, TenKhachHang) VALUES
('DH001', '2025-11-28', 'Trần Văn A'),
('DH002', '2025-11-29', 'Nguyễn Thị B'),
('DH003', '2025-11-30', 'Lê Văn C'),
('DH004', '2025-12-01', 'Hoàng Thị D');

INSERT INTO ChiTietDonHang (MaDonHang, MaSach, SoLuong, DonGia) VALUES
('DH001', 'S0001', 2, 95000.00),
('DH001', 'S0004', 1, 80000.00),
('DH002', 'S0002', 1, 120000.00),
('DH002', 'S0003', 3, 150000.00),
('DH003', 'S0005', 1, 110000.00),
('DH003', 'S0006', 2, 75000.00),
('DH004', 'S0007', 3, 90000.00),
('DH004', 'S0008', 5, 50000.00);


