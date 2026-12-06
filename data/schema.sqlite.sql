-- Lược đồ FinLab (SQLite) – CSE703179
PRAGMA foreign_keys = ON;
CREATE TABLE customers (customer_id TEXT PRIMARY KEY, ho_ten TEXT NOT NULL, ngay_sinh TEXT NOT NULL, gioi_tinh TEXT,
  tinh_thanh TEXT, email TEXT UNIQUE NOT NULL, so_dien_thoai TEXT, cccd_che TEXT, muc_kyc TEXT CHECK (muc_kyc IN ('Cơ bản','Đầy đủ','Nâng cao')),
  ngay_dang_ky TEXT, trang_thai TEXT CHECK (trang_thai IN ('Hoạt động','Tạm khóa')));
CREATE TABLE accounts (account_id TEXT PRIMARY KEY, customer_id TEXT NOT NULL REFERENCES customers(customer_id),
  loai_tai_khoan TEXT NOT NULL, so_tai_khoan TEXT UNIQUE NOT NULL, so_du INTEGER NOT NULL CHECK (so_du >= 0), tien_te TEXT DEFAULT 'VND',
  ngay_mo TEXT, han_muc_ngay INTEGER);
CREATE TABLE merchants (merchant_id TEXT PRIMARY KEY, ten_don_vi TEXT NOT NULL, mcc TEXT, nganh TEXT, tinh_thanh TEXT, chap_nhan_vietqr TEXT);
CREATE TABLE transactions (txn_id TEXT PRIMARY KEY, account_id TEXT NOT NULL REFERENCES accounts(account_id), thoi_gian TEXT NOT NULL,
  kenh TEXT, huong TEXT CHECK (huong IN ('Chi','Thu')), so_tien INTEGER NOT NULL CHECK (so_tien > 0), merchant_id TEXT REFERENCES merchants(merchant_id),
  trang_thai TEXT, ma_loi TEXT, yeu_cau_sinh_trac TEXT, diem_rui_ro REAL, nghi_ngo TEXT);
CREATE TABLE securities (ma TEXT PRIMARY KEY, nhom TEXT);
CREATE TABLE prices (ngay TEXT, ma TEXT REFERENCES securities(ma), gia_dong_cua INTEGER, PRIMARY KEY (ngay, ma));
CREATE TABLE portfolio (customer_id TEXT REFERENCES customers(customer_id), ma TEXT REFERENCES securities(ma), so_luong INTEGER, ngay_mua TEXT);
CREATE INDEX idx_txn_acc_time ON transactions(account_id, thoi_gian);
CREATE INDEX idx_txn_time ON transactions(thoi_gian);
