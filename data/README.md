# BỘ DỮ LIỆU FINLAB — HỌC PHẦN CSE703179

**Học phần:** Thiết kế website ứng dụng trong công nghệ tài chính (CSE703179, 03 tín chỉ)
**Đơn vị:** Khoa Hệ thống thông tin — Trường Công nghệ thông tin, Đại học Phenikaa
**Giảng viên:** TS. Nguyễn Văn Tánh — tanh.nguyenvan@phenikaa-uni.edu.vn
**Phiên bản:** 1.0 — tháng 11/2026

> **Toàn bộ dữ liệu là dữ liệu mô phỏng**, được sinh tất định bằng chương trình với hạt giống cố định. Họ tên, số điện thoại (đầu số `0000`), số tài khoản (đầu số `99`), số căn cước (đã che), email (tên miền `finlab.test`), lãi suất, tỷ giá, giá chứng khoán đều không phải dữ liệu thật. Không dùng bộ dữ liệu này để đưa ra quyết định tài chính.

---

## 1. Danh mục tệp

| Tệp | Số bản ghi | Dùng ở buổi | Nội dung |
|---|:--:|:--:|---|
| `urls_khao_sat.csv` | 12 | TH1 (B02) | Danh sách trang công khai để quan sát bằng DevTools |
| `products.json` | 5 sản phẩm | TH2 (B04) | Sản phẩm của ngân hàng mô phỏng FinLab Bank, lãi suất tiết kiệm tham khảo |
| `customers_form_test.csv` | 10 ca | TH3 (B06) | Ca kiểm thử form mở tài khoản: hợp lệ và không hợp lệ |
| `customers.csv` | 500 | TH3, TH8 | Khách hàng mô phỏng |
| `accounts.csv` | 692 | TH4, TH8 | Tài khoản thanh toán, tiết kiệm, ví điện tử |
| `merchants.csv` | 120 | TH4, TH5 | Đơn vị chấp nhận thanh toán, mã ngành MCC |
| `transactions.csv` | 12.000 | TH4, TH5, TH8 | Giao dịch 01/01/2026 – 31/10/2026, theo thời gian |
| `loan_products.json` | 3 sản phẩm, 5 ca | TH6 (B12) | Sản phẩm vay và ca kiểm thử có kết quả tính sẵn |
| `fx_rates.json` | 217 ngày | TH7 (B14) | Tỷ giá mô phỏng 7 ngoại tệ, ngày làm việc |
| `securities.csv`, `prices.csv`, `portfolio.csv` | 7 / 1.519 / 281 | TH9 (B18) | Mã chứng khoán mô phỏng, giá đóng cửa, danh mục 80 khách hàng |
| `schema.sqlite.sql`, `finlab.sqlite` | 7 bảng | TH8, TH9 | Lược đồ và cơ sở dữ liệu SQLite đã nạp sẵn |
| `validate.py` | — | Mọi buổi | Kiểm tra mã băm, khóa, tham chiếu, ca kiểm thử |
| `SHA256SUMS.txt` | — | — | Mã băm SHA-256 của các tệp dữ liệu |

## 2. Từ điển dữ liệu chính

### 2.1. `customers.csv`
| Cột | Kiểu | Ý nghĩa |
|---|---|---|
| `customer_id` | chuỗi | Mã khách hàng `KH0001`…`KH0500` (khóa chính) |
| `ho_ten` | chuỗi | Họ tên mô phỏng |
| `ngay_sinh` | ngày ISO 8601 | `YYYY-MM-DD` |
| `gioi_tinh`, `tinh_thanh` | chuỗi | Thông tin nhân khẩu học mô phỏng |
| `email` | chuỗi | Duy nhất, tên miền `finlab.test` |
| `so_dien_thoai` | chuỗi | 10 chữ số, đầu `0000` (không phải số thật) |
| `cccd_che` | chuỗi | Số căn cước đã che, minh họa nguyên tắc tối thiểu hóa dữ liệu |
| `muc_kyc` | chuỗi | `Cơ bản`, `Đầy đủ`, `Nâng cao` |
| `ngay_dang_ky`, `trang_thai` | ngày, chuỗi | `Hoạt động` hoặc `Tạm khóa` |

### 2.2. `accounts.csv`
`account_id` (khóa chính, `TK00001`…), `customer_id` (khóa ngoại), `loai_tai_khoan` (`Thanh toán`, `Tiết kiệm`, `Ví điện tử`), `so_tai_khoan` (10 chữ số, đầu `99`), `so_du` (đồng, số nguyên không âm), `tien_te`, `ngay_mo`, `han_muc_ngay` (đồng; `0` với tài khoản tiết kiệm).

### 2.3. `transactions.csv`
| Cột | Ý nghĩa |
|---|---|
| `txn_id` | `GD000001`…, tăng dần theo thời gian |
| `account_id` | Tài khoản phát sinh giao dịch |
| `thoi_gian` | ISO 8601 có múi giờ `+07:00` |
| `kenh` | `VietQR`, `Thẻ`, `Ví điện tử`, `Internet Banking`, `NAPAS 247` |
| `huong` | `Chi` hoặc `Thu` |
| `so_tien` | Đồng, số nguyên dương |
| `merchant_id` | Rỗng với giao dịch chuyển tiền giữa cá nhân |
| `trang_thai`, `ma_loi` | `Thành công`, `Thất bại` (kèm mã lỗi `E01`…`E04`), `Đang xử lý` |
| `yeu_cau_sinh_trac` | `Có` khi giao dịch chi trên 10 triệu đồng — minh họa ngưỡng theo QĐ 2345/QĐ-NHNN; bộ dữ liệu không mô phỏng ngưỡng cộng dồn 20 triệu đồng/ngày |
| `diem_rui_ro`, `nghi_ngo` | Điểm rủi ro mô phỏng 0–0,99; `nghi_ngo = Có` khi điểm ≥ 0,30 |

### 2.4. Tệp JSON
- `products.json`: `san_pham[]` (mã, nhóm, tên, mô tả, điểm nổi bật), `lai_suat_tiet_kiem_tham_khao[]`.
- `loan_products.json`: `san_pham_vay[]`, `ca_kiem_thu[]` với `tra_hang_thang_lam_tron` tính theo công thức niên kim `A = P·r / (1 − (1 + r)^−n)`, `r` = lãi suất năm / 12.
- `fx_rates.json`: `du_lieu[]`, mỗi phần tử có `ngay` và các khóa `USD`, `EUR`, `JPY`, `SGD`, `CNY`, `KRW`, `THB` gồm `mua`, `ban`, `trung_tam` (đồng cho 1 đơn vị ngoại tệ).

## 3. Cách dùng nhanh

```bash
# Kiểm tra bộ dữ liệu sau khi tải về
python validate.py              # Windows
python3 validate.py             # macOS, Linux

# Mở cơ sở dữ liệu SQLite
sqlite3 finlab.sqlite "SELECT kenh, COUNT(*), SUM(so_tien) FROM transactions GROUP BY kenh;"

# Phục vụ tệp JSON qua HTTP để thực hành Fetch API (TH7)
python -m http.server 8000      # sau đó mở http://localhost:8000/fx_rates.json
```

## 4. Quy tắc sử dụng
1. Chỉ dùng cho mục đích học tập trong học phần CSE703179.
2. Không thay đổi tệp gốc; sao chép vào thư mục dự án `finlab-wallet/data/` trước khi chỉnh sửa.
3. Trong báo cáo, ghi rõ: *“Dữ liệu mô phỏng — Bộ dữ liệu FinLab, CSE703179, phiên bản 1.0”*.
4. Khi `validate.py` báo lỗi, tải lại bộ dữ liệu từ Canvas.
