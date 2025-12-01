
USE QLSach


CREATE TABLE TacGia (
    MaTacGia VARCHAR(10) NOT NULL PRIMARY KEY,
    TenTacGia NVARCHAR(50) NOT NULL
);


CREATE TABLE TheLoai (
    MaTheLoai VARCHAR(10) NOT NULL PRIMARY KEY,
    TenTheLoai NVARCHAR(20) NOT NULL
);


CREATE TABLE NhaXuatBan (
    MaNXB VARCHAR(10) NOT NULL PRIMARY KEY,
    TenNXB NVARCHAR(50) NOT NULL
);


CREATE TABLE Sach (
    MaSach VARCHAR(15) NOT NULL PRIMARY KEY,
    TenSach NVARCHAR(150) NOT NULL,
    MaTacGia VARCHAR(10) NOT NULL,
    MaTheLoai VARCHAR(10) NOT NULL,
    MaNXB VARCHAR(10) NOT NULL,
    Soluongton INT NOT NULL DEFAULT(0),
    DonGia DECIMAL(10,2) DEFAULT(0),
    FOREIGN KEY (MaTacGia) REFERENCES TacGia(MaTacGia),
    FOREIGN KEY (MaTheLoai) REFERENCES TheLoai(MaTheLoai),
    FOREIGN KEY (MaNXB) REFERENCES NhaXuatBan(MaNXB)
);


CREATE TABLE DonHang (
    MaDonHang VARCHAR(10) PRIMARY KEY NOT NULL,
    NgayLap DATE,
    TenKhachHang NVARCHAR(100),
    TongTien DECIMAL(10,2) default(0)
);


CREATE TABLE ChiTietDonHang (
    MaDonHang VARCHAR(10) NOT NULL,
    MaSach VARCHAR(15) NOT NULL,
    SoLuong INT NOT NULL DEFAULT(0),
    DonGia DECIMAL(10,2) DEFAULT(0),
    PRIMARY KEY (MaDonHang, MaSach),
    FOREIGN KEY (MaDonHang) REFERENCES DonHang(MaDonHang),
    FOREIGN KEY (MaSach) REFERENCES Sach(MaSach)
);

INSERT INTO TacGia (MaTacGia, TenTacGia) VALUES
('TG001', N'Nguy?n Nh?t Ánh'),
('TG002', N'Haruki Murakami'),
('TG003', N'J.K. Rowling');
INSERT INTO TacGia (MaTacGia, TenTacGia) VALUES
('TG004', N'Tô Hoài'),
('TG005', N'Ngô T?t T?');

INSERT INTO TheLoai (MaTheLoai, TenTheLoai) VALUES
('TL01', N'Ti?u thuy?t'),
('TL02', N'Khoa h?c vi?n t??ng'),
('TL03', N'Truy?n thi?u nhi');
INSERT INTO TheLoai (MaTheLoai, TenTheLoai) VALUES
('TL04', N'Sách giáo khoa'),
('TL05', N'Trinh thám');

INSERT INTO NhaXuatBan (MaNXB, TenNXB) VALUES
('NXB01', N'NXB Tr?'),
('NXB02', N'NXB Kim ??ng');
INSERT INTO NhaXuatBan (MaNXB, TenNXB) VALUES
('NXB03', N'NXB Giáo d?c'),
('NXB04', N'NXB V?n h?c');


INSERT INTO Sach (MaSach, TenSach, MaTacGia, MaTheLoai, MaNXB, Soluongton, DonGia) VALUES
('S0005', N'Truy?n Ki?u', 'TG004', 'TL01', 'NXB04', 70, 110000.00),
('S0006', N'D? Mèn Phiêu L?u Ký', 'TG004', 'TL03', 'NXB02', 85, 75000.00),
('S0007', N'T?t ?èn', 'TG005', 'TL01', 'NXB04', 50, 90000.00),
('S0008', N'Hình h?c 12', 'TG001', 'TL04', 'NXB03', 100, 50000.00); 


INSERT INTO Sach (MaSach, TenSach, MaTacGia, MaTheLoai, MaNXB, Soluongton, DonGia) VALUES
('S0001', N'M?t Bi?c', 'TG001', 'TL01', 'NXB01', 45, 95000.00),
('S0002', N'R?ng Na Uy', 'TG002', 'TL01', 'NXB01', 30, 120000.00),
('S0003', N'Harry Potter và Hòn ?á Phù th?y', 'TG003', 'TL03', 'NXB02', 60, 150000.00),
('S0004', N'Cho tôi xin m?t vé ?i tu?i th?', 'TG001', 'TL03', 'NXB01', 55, 80000.00);

INSERT INTO DonHang (MaDonHang, NgayLap, TenKhachHang) VALUES
('DH001', '2025-11-28', N'Tr?n V?n A'),
('DH002', '2025-11-29', N'Nguy?n Th? B');
INSERT INTO DonHang (MaDonHang, NgayLap, TenKhachHang) VALUES
('DH003', '2025-11-30', N'Lê V?n C'),
('DH004', '2025-12-01', N'Hoàng Th? D');

INSERT INTO ChiTietDonHang (MaDonHang, MaSach, SoLuong, DonGia) VALUES
('DH001', 'S0001', 2, 95000.00),
('DH001', 'S0004', 1, 80000.00),
('DH002', 'S0002', 1, 120000.00),
('DH002', 'S0003', 3, 150000.00);
INSERT INTO ChiTietDonHang (MaDonHang, MaSach, SoLuong, DonGia) VALUES
('DH003', 'S0005', 1, 110000.00),
('DH003', 'S0006', 2, 75000.00),
('DH004', 'S0007', 3, 90000.00),
('DH004', 'S0008', 5, 50000.00);

